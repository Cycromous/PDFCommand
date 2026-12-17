import os
import sys

import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "PDFCommand")))

from PDFSplitter import parse_page_range


def test_parse_single_page():
    result = parse_page_range("1", 10)
    assert result == [0]


def test_parse_range():
    result = parse_page_range("1-4", 10)
    assert result == [0, 1, 2, 3]


def test_parse_complex_range():
    result = parse_page_range("1-3, 5, 8-10", 10)
    assert result == [0, 1, 2, 4, 7, 8, 9]


def test_parse_range_with_whitespace():
    result = parse_page_range(" 2 - 4 ,  6 ", 10)
    assert result == [1, 2, 3, 5]


def test_parse_overlapping_deduplication():
    result = parse_page_range("1-3, 2-4", 10)
    assert result == [0, 1, 2, 3]


def test_parse_inverted_range_raises_error():
    with pytest.raises(ValueError, match="start page is after end page"):
        parse_page_range("5-2", 10)


def test_parse_out_of_bounds_raises_error():
    with pytest.raises(IndexError, match="out of bounds"):
        parse_page_range("1-15", 10)


def test_parse_invalid_string_raises_error():
    with pytest.raises(ValueError):
        parse_page_range("abc", 10)

