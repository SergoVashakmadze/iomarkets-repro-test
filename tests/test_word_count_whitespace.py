import pytest

from textkit import word_count


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("one two", 2),  # single space
        ("one  two", 2),  # double space
        ("one   two", 2),  # multiple spaces
        ("one\ntwo three", 3),  # newline
        ("one\ttwo", 2),  # tab
        ("", 0),  # empty string
        (" ", 0),  # whitespace-only
        ("   ", 0),  # whitespace-only, multiple spaces
        ("\n\t", 0),  # whitespace-only, newline and tab
        (" one  two ", 2),  # leading/trailing whitespace
        (" one\ttwo\n\nthree ", 3),  # mixed whitespace and padding
        ("one two three", 3),  # single-space text preserved
    ],
)
def test_word_count_splits_on_any_whitespace(text, expected):
    assert word_count(text) == expected
