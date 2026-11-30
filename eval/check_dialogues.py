"""Check the hand-written test data in eval/dialogues/.

For every dialogue it verifies that:
  - meta.json has the required fields;
  - every medication name in meta.json -> drug_names appears in script.txt;
  - every "quote" in expected_card.json is really said in script.txt
    (the same rule the server will apply to AI-generated cards).

With --fix it also fills "segment_ids" in expected_card.json with the
numbers of the script lines where each quote was found (0 = first spoken line).

Usage:
    python -m eval.check_dialogues          # only check
    python -m eval.check_dialogues --fix    # check and fill segment_ids
"""

import argparse
import json
import sys

from eval.dataset import DIALOGUES_DIR, load_all_dialogues
from eval.metrics import drug_name_found, normalize_text

REQUIRED_META = ["specialty", "language", "output_language", "drug_names"]
LIST_FIELDS = ["complaints", "doctor_findings", "diagnosis", "medications",
               "tests_and_procedures", "lifestyle_instructions", "warning_signs", "unclear_items"]


def find_quote(quote: str, lines: list[dict]) -> list[int]:
    """Return ids of script lines that contain the quote (after normalization)."""
    target = normalize_text(quote)
    return [line["id"] for line in lines if target and target in normalize_text(line["text"])]


def card_facts(card: dict):
    """Yield every fact object of a card that may carry a quote."""
    for field in LIST_FIELDS:
        for fact in card.get(field) or []:
            yield field, fact
    if card.get("follow_up"):
        yield "follow_up", card["follow_up"]


def check_dialogue(dialogue: dict, fix: bool) -> list[str]:
    problems = []
    meta, lines, card = dialogue["meta"], dialogue["lines"], dialogue["expected_card"]

    for key in REQUIRED_META:
        if key not in meta:
            problems.append(f"meta.json: missing '{key}'")
    for drug in meta.get("drug_names", []):
        if not drug_name_found(drug, dialogue["reference_text"]):
            problems.append(f"meta.json: drug '{drug}' is not in script.txt")

    if card is None:
        return problems + ["expected_card.json is missing"]

    for field, fact in card_facts(card):
        quote = fact.get("quote")
        if not quote:
            if field != "unclear_items":
                problems.append(f"{field}: fact without quote: {fact.get('value') or fact.get('name')}")
            continue
        found = find_quote(quote, lines)
        if not found:
            problems.append(f"{field}: quote not in script: «{quote}»")
        elif fix:
            fact["segment_ids"] = found

    if fix:
        path = DIALOGUES_DIR / dialogue["id"] / "expected_card.json"
        path.write_text(json.dumps(card, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return problems


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--fix", action="store_true", help="fill segment_ids in expected cards")
    args = parser.parse_args()

    total_problems = 0
    for dialogue in load_all_dialogues():
        problems = check_dialogue(dialogue, args.fix)
        status = "OK" if not problems else f"{len(problems)} problem(s)"
        print(f"{dialogue['id']:40} {status}")
        for problem in problems:
            print(f"    - {problem}")
        total_problems += len(problems)
    sys.exit(1 if total_problems else 0)


if __name__ == "__main__":
    main()
