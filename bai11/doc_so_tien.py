DIGITS = "0123456789"

def digits_value(digits):
    """Convert a string of digits to an integer using recursion."""

    if not isinstance(digits, str) or digits == "":
        return None

    def read_at(index):
      
        if index == 0:
            char = digits[0]
            if char not in DIGITS:
                return None
            return DIGITS.index(char)

        previous_value = read_at(index - 1)
        if previous_value is None:
            return None

        char = digits[index]
        if char not in DIGITS:
            return None

        return previous_value * 10 + DIGITS.index(char)

    return read_at(len(digits) - 1)


def parse_amount(text):
    """Parse an amount with optional thousand separators and trailing 'đ'."""

    if not isinstance(text, str):
        return None

    cleaned = text.strip()

    if cleaned.endswith("đ"):
        cleaned = cleaned[:-1].strip()

    if cleaned == "":
        return None

    if "." in cleaned:
        groups = cleaned.split(".")
        if not (1 <= len(groups[0]) <= 3):
            return None

        for group in groups[1:]:
            if len(group) != 3:
                return None

        digits = "".join(groups)
    else:
        if cleaned == "":
            return None
        for char in cleaned:
            if char not in DIGITS:
                return None
        digits = cleaned

    return digits_value(digits)


def total_amounts(texts):
    """Return (sum of valid amounts, number of invalid rows) recursively."""

    if not isinstance(texts, list):
        return (0, 1)

    def process_at(index):
        if index >= len(texts):
            return (0, 0)

        current_value = parse_amount(texts[index])
        remaining_total, remaining_invalid = process_at(index + 1)

        if current_value is None:
            return (remaining_total, remaining_invalid + 1)

        return (remaining_total + current_value, remaining_invalid)

    return process_at(0)
