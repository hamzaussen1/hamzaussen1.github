"""Tests for the evaluation helpers. Run: python -m pytest eval/tests"""

from eval.check_dialogues import check_dialogue
from eval.dataset import load_all_dialogues, parse_script
from eval.metrics import drug_name_found, edit_distance, normalize_text, word_error_rate
from server.providers.stt_base import words_to_segments


def test_normalize_removes_punctuation_and_case():
    assert normalize_text("Сәлеметсіз бе, ДОКТОР! Всё хорошо?") == "сәлеметсіз бе доктор все хорошо"


def test_edit_distance_words():
    assert edit_distance("a b c".split(), "a x c".split()) == 1  # one substitution
    assert edit_distance("a b c".split(), "a c".split()) == 1    # one deletion
    assert edit_distance([], "a b".split()) == 2                 # two insertions


def test_wer_perfect_and_wrong():
    assert word_error_rate("Пить семь дней", "пить, семь дней.") == 0.0
    assert word_error_rate("Пить семь дней", "пить три дня") == 2 / 3


def test_wer_mixed_language():
    ref = "Омепразол күніне екі рет, утром и вечером"
    hyp = "омепразол күніне екі рет утром и вечером"
    assert word_error_rate(ref, hyp) == 0.0


def test_drug_found_with_kazakh_and_russian_endings():
    assert drug_name_found("парацетамол", "парацетамолды ішесіз")
    assert drug_name_found("хлоргексидин", "полоскать раствором хлоргексидина")


def test_drug_found_with_small_typo_but_not_other_word():
    assert drug_name_found("амоксиклав", "амаксиклав бір таблетка")
    assert not drug_name_found("амоксиклав", "аспирин бір таблетка")
    # strict mode: a one-letter mistake is not "exact"
    assert not drug_name_found("називин", "назирин тамызасыз", threshold=1.0)
    assert drug_name_found("називин", "називинді тамызасыз", threshold=1.0)


def test_parse_script_skips_comments_and_stage_directions():
    lines = parse_script("# comment\n[pause]\nВрач: Привет [тихо] всем.\nМама: Да.\n")
    assert [l["text"] for l in lines] == ["Привет всем.", "Да."]
    assert lines[0]["speaker"] == "Врач"


def test_words_to_segments_splits_on_sentence_end_and_pause():
    words = [
        {"text": "Сәлем.", "start": 0.0, "end": 0.5},
        {"text": "Қалай", "start": 0.6, "end": 0.9},
        {"text": "жағдай", "start": 3.0, "end": 3.4},  # long pause before
    ]
    segments = words_to_segments(words)
    assert [s.text for s in segments] == ["Сәлем.", "Қалай", "жағдай"]
    assert segments[2].start == 3.0


def test_all_test_dialogues_are_consistent():
    """Every quote in every expected card must really be in the script."""
    for dialogue in load_all_dialogues():
        assert check_dialogue(dialogue, fix=False) == [], dialogue["id"]
