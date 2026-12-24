"""Summarize destinations of calls from Bangalore fixed lines (Udacity Task 3)."""

import csv

BANGALORE = "(080)"


def destination_code(number):
    """Extract a fixed-line area code, telemarketer prefix or mobile prefix."""
    if number.startswith("(0") and ")" in number:
        return number[: number.index(")") + 1]
    if number.startswith("140"):
        return "140"
    if number.startswith(("7", "8", "9")) and " " in number:
        return number[:4]
    return None


def summarize(rows):
    codes = set()
    total = local = 0
    for caller, recipient, _, _ in rows:
        if not caller.startswith(BANGALORE):
            continue
        total += 1
        if recipient.startswith(BANGALORE):
            local += 1
        code = destination_code(recipient)
        if code is not None:
            codes.add(code)
    return sorted(codes), (100 * local / total if total else None)


def main():
    with open("calls.csv", newline="", encoding="utf-8") as calls:
        codes, percentage = summarize(csv.reader(calls))
    print("The numbers called by people in Bangalore have codes:")
    for code in codes:
        print(code)
    if percentage is None:
        print("No calls from fixed lines in Bangalore.")
    else:
        print(
            f"{percentage:.2f} percent of calls from fixed lines in Bangalore "
            "are calls to other fixed lines in Bangalore."
        )


if __name__ == "__main__":
    main()
