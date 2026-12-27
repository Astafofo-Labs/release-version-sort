import re
from typing import Any, Dict, List, Tuple

def is_valid_version(s: str) -> bool:
    """
    Checks if a string is a valid version: three dot-separated
    nonnegative ASCII decimal integers, each up to 9 digits,
    no leading zeros except for the digit 0.
    """
    pattern = r'^(0|[1-9]\d{0,8})\.(0|[1-9]\d{0,8})\.(0|[1-9]\d{0,8})$'
    return bool(re.match(pattern, s))

def parse_version(s: str) -> Tuple[int, int, int]:
    """
    Converts a valid version string into a tuple of integers for comparison.
    """
    return tuple(map(int, s.split('.')))

def solve(value: List[str]) -> Dict[str, List[str]]:
    """
    Processes a list of version strings. Returns a dictionary with
    'valid' versions sorted descending and 'invalid' versions in input order.
    """
    valid: List[str] = []
    invalid: List[str] = []

    for item in value:
        if is_valid_version(item):
            valid.append(item)
        else:
            invalid.append(item)

    # Sort valid versions uniquely and descending
    # Convert to tuple, sort, then convert back to string
    unique_valid = sorted(
        list(set(valid)), 
        key=lambda v: parse_version(v), 
        reverse=True
    )

    return {
        "valid": unique_valid,
        "invalid": invalid
    }
