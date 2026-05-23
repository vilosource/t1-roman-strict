import pytest

from roman import parse_roman


def test_roman_basic():
    assert parse_roman("I") == 1
    assert parse_roman("IV") == 4
    assert parse_roman("IX") == 9
    assert parse_roman("LVIII") == 58
    assert parse_roman("MCMXCIV") == 1994
    assert parse_roman("MMMCMXCIX") == 3999


def test_roman_non_canonical_iiii():
    with pytest.raises(ValueError):
        parse_roman("IIII")


def test_roman_non_canonical_vv():
    with pytest.raises(ValueError):
        parse_roman("VV")


def test_roman_non_canonical_ic():
    with pytest.raises(ValueError):
        parse_roman("IC")


def test_roman_non_canonical_iiv():
    with pytest.raises(ValueError):
        parse_roman("IIV")


def test_roman_empty():
    with pytest.raises(ValueError):
        parse_roman("")


def test_roman_lowercase():
    with pytest.raises(ValueError):
        parse_roman("viii")


def test_roman_whitespace():
    with pytest.raises(ValueError):
        parse_roman("X X")


def test_roman_invalid_character():
    with pytest.raises(ValueError):
        parse_roman("ABC")


def test_roman_maximum():
    assert parse_roman("MMMCMXCIX") == 3999


def test_roman_over_maximum():
    with pytest.raises(ValueError):
        parse_roman("MMMM")