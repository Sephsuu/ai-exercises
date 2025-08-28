import re

phone_numbers = [
    "09171234567",    # ✅ valid (PH mobile, 11 digits, starts with 09)
    "09987654321",    # ✅ valid
    "091234567",      # ❌ invalid (too short)
    "091234567890",   # ❌ invalid (too long)
    "1234567890",     # ❌ invalid (doesn’t start with 09)
    "+639171234567",  # ✅ valid (international format with +63)
    "639171234567",   # ✅ valid (without + but starts with 63)
    "08123456789",    # ❌ invalid (starts with 08)
    "0917-123-4567",  # ✅ valid (formatted with dashes)
    "(0917)1234567",  # ✅ valid (formatted with parentheses)
    "09AB1234567",    # ❌ invalid (letters inside)
    "0917 123 4567",  # ✅ valid (spaces allowed)
]

patterns = [
    r"^09\d{9}",

    r"^\+\d{12}",

    r"\d{4}-\d{3}-\d{4}",

    r"\(\d{4}\)\d{7}",

    r"\d{4} \d{3} \d{4}"
]

matches = [i for i in phone_numbers if re.findall(patterns[4], i)]

print(matches)