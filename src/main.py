from parse import (
    get_voyager_date,
    get_rfc1149_date,
    get_brain_codepoint,
    get_btc_genesis_date,
    get_kr2_isbn10,
)
import hashlib


def build_flag() -> str:
    voyager_date = get_voyager_date()
    rfc_date = get_rfc1149_date()
    brain_cp = get_brain_codepoint()
    btc_date = get_btc_genesis_date()
    isbn10 = get_kr2_isbn10()

    return f"FLAG{{{voyager_date}-{rfc_date}-{brain_cp}-{btc_date}-{isbn10}}}"


def main():
    flag = build_flag()
    print("Flag:", flag)
    sha = hashlib.sha256(flag.encode("utf-8")).hexdigest()
    print("SHA-256:", sha)


if __name__ == "__main__":
    main()
