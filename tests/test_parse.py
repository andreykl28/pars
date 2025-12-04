import sys
sys.path.append("src")
from parse import (
    get_voyager_date,
    get_rfc1149_date,
    get_brain_codepoint,
    get_btc_genesis_date,
    get_kr2_isbn10,
)


def test_voyager():
    assert get_voyager_date() == "19770905"


def test_rfc():
    assert get_rfc1149_date() == "19900401"


def test_brain():
    assert get_brain_codepoint() == "1F9E0"


def test_btc():
    assert get_btc_genesis_date() == "20090103"


def test_isbn():
    assert get_kr2_isbn10() == "0131103628"
