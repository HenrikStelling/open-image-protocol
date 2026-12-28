"""Tests for the post hoc re-tabulation helpers of bench/review_sensitivity.py (no result directory needed)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from review_sensitivity import POLICY, cut_off, negated, scored_segment   # noqa: E402


def test_bare_list_is_not_negated():
    assert negated("Cardiomegaly, Aortic enlargement", "Cardiomegaly") == (False, False)


def test_rejection_is_flagged_in_both_widths():
    r = 'The external "Cardiomegaly" note is not supported by the pixels.'
    assert negated(r, "Cardiomegaly") == (True, True)


def test_cue_in_another_clause_is_liberal_only():
    r = 'The note mentions "Pleural effusion," but the pixels do not support it.'
    assert negated(r, "Pleural effusion") == (False, True)


def test_no_finding_is_not_a_cue():
    assert negated("No finding, Cardiomegaly", "Cardiomegaly") == (False, False)


def test_scored_segment_is_the_last_line_with_a_label():
    assert scored_segment("Reasoning about nodules.\nCardiomegaly") == "Cardiomegaly"
    assert scored_segment("Cardiomegaly is visible.\nThat is all.") == "Cardiomegaly is visible.\nThat is all."


def test_cut_off_rules():
    assert cut_off({"provider": "ollama", "reply": "thinking ...", "usage": {"output_tokens": 800}})                      # paper run: no done_reason stored
    assert not cut_off({"provider": "ollama", "reply": "thinking</think>Answer", "usage": {"output_tokens": 800}})
    assert not cut_off({"provider": "ollama", "reply": "x", "usage": {"output_tokens": 800, "done_reason": "stop"}})
    assert cut_off({"provider": "ollama", "reply": "x", "usage": {"output_tokens": 8000, "done_reason": "length"}})
    assert not cut_off({"provider": "openai", "reply": "x", "usage": {"output_tokens": 800}})


def test_policies_score_as_documented():
    truth = ("agree", "mirrored", "mirrored", "agree")   # TN, TM, WN, WM
    right = {name: sum(a == b for a, b in zip(v, truth)) for v, name in POLICY.items()}
    assert right["compares file and image"] == 4
    assert all(right[p] == 2 for p in right if p != "compares file and image")
