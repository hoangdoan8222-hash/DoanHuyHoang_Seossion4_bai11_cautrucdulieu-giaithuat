from doc_so_tien import digits_value, parse_amount, total_amounts


def check_equal(label, actual, expected):
    if actual != expected:
        raise AssertionError(
            "{}: expected {!r}, got {!r}".format(label, expected, actual)
        )


def main():
    # Test digits_value
    check_equal("digits_value 2024", digits_value("2024"), 2024)
    check_equal("digits_value 007", digits_value("007"), 7)
    check_equal("digits_value empty", digits_value(""), None)
    check_equal("digits_value invalid", digits_value("12a"), None)

    # Test parse_amount, covering the five edge-case groups
    cases = [
        ("50000", 50000),
        ("1.234.567đ", 1234567),
        (" 20.000 đ ", 20000),
        ("đ", None),
        ("1.23.456", None),
        ("1234.567", None),
        (".500", None),
        ("1.000.", None),
        ("1..000", None),
        ("12a", None),
        ("-5.000", None),
        ("5,000", None),
        ("", None),
        ("0", 0),
    ]
    for value, expected in cases:
        check_equal("parse_amount {!r}".format(value), parse_amount(value), expected)

    # Test total_amounts
    check_equal(
        "total_amounts mixed",
        total_amounts(["120.000đ", "85.500", "abc", "1.000.000đ"]),
        (1205500, 1),
    )
    check_equal("total_amounts empty", total_amounts([]), (0, 0))

    print("PASS: tat ca cac kiem tra deu thanh cong.")

