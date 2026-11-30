"""Simple text metrics for evaluating speech recognition.

Everything here is written by hand (no extra libraries) so that every
line can be explained:

- normalize_text(): makes texts comparable (lowercase, no punctuation).
- edit_distance(): classic Levenshtein distance (dynamic programming).
- word_error_rate(): WER = (substitutions + deletions + insertions) / reference words.
- drug_name_found(): checks if a medication name was recognized, allowing
  Kazakh/Russian word endings and small spelling differences.
"""

import re

# Letters we keep: Latin, Cyrillic (incl. Kazakh letters), digits.
_NOT_A_WORD_CHAR = re.compile(r"[^0-9a-zа-яёәғқңөұүһі]+")


def normalize_text(text: str) -> str:
    """Lowercase, unify similar letters, remove punctuation, collapse spaces."""
    text = text.lower()
    text = text.replace("ё", "е")
    # Speech recognizers sometimes write Kazakh 'і' as Latin 'i' or Ukrainian 'і'.
    text = text.replace("i", "і") if _looks_cyrillic(text) else text
    text = _NOT_A_WORD_CHAR.sub(" ", text)
    return " ".join(text.split())


def _looks_cyrillic(text: str) -> bool:
    cyr = sum(1 for ch in text if "а" <= ch <= "я" or ch in "әғқңөұүһі")
    lat = sum(1 for ch in text if "a" <= ch <= "z")
    return cyr > lat


def edit_distance(ref: list, hyp: list) -> int:
    """Minimum number of insert/delete/replace steps to turn `ref` into `hyp`.

    Works for lists of words (for WER) and for strings (letters).
    We keep only two rows of the table to save memory.
    """
    previous = list(range(len(hyp) + 1))
    for i in range(1, len(ref) + 1):
        current = [i] + [0] * len(hyp)
        for j in range(1, len(hyp) + 1):
            cost = 0 if ref[i - 1] == hyp[j - 1] else 1
            current[j] = min(
                previous[j] + 1,         # deletion
                current[j - 1] + 1,      # insertion
                previous[j - 1] + cost,  # substitution (or match)
            )
        previous = current
    return previous[len(hyp)]


def word_errors(reference: str, hypothesis: str) -> tuple[int, int]:
    """Return (number of word errors, number of reference words)."""
    ref_words = normalize_text(reference).split()
    hyp_words = normalize_text(hypothesis).split()
    return edit_distance(ref_words, hyp_words), len(ref_words)


def word_error_rate(reference: str, hypothesis: str) -> float:
    errors, total = word_errors(reference, hypothesis)
    return errors / total if total else 0.0


def similarity(a: str, b: str) -> float:
    """1.0 = identical strings, 0.0 = completely different (letter level)."""
    if not a and not b:
        return 1.0
    return 1 - edit_distance(list(a), list(b)) / max(len(a), len(b))


def drug_name_found(drug: str, hypothesis: str, threshold: float = 0.8) -> bool:
    """Was this medication name recognized somewhere in the transcript?

    Kazakh and Russian add endings to words ("парацетамолды", "омепразола"),
    so we compare the drug name with the *beginning* of each word of the same
    length. A small typo ("амаксиклав") still counts if similarity >= threshold.
    Multi-word names ("де нол") are compared against groups of words.
    """
    drug_words = normalize_text(drug).split()
    hyp_words = normalize_text(hypothesis).split()
    if not drug_words:
        return False
    target = " ".join(drug_words)
    n = len(drug_words)
    for start in range(len(hyp_words) - n + 1):
        candidate = " ".join(hyp_words[start:start + n])
        if similarity(target, candidate[:len(target)]) >= threshold:
            return True
    # Recognizers often glue or split names: "де-нол" -> "денол".
    glued_hyp = "".join(hyp_words)
    return "".join(drug_words) in glued_hyp
