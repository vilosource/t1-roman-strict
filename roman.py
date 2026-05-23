def parse_roman(s: str) -> int:
    """Parse a canonical Roman numeral and return its integer value.

    Only accepts canonical forms up to 3999 (MMMCMXCIX).
    Rejects non-canonical encodings like IIII, VV, IC, IIV, etc.
    """
    if not s:
        raise ValueError("Empty string is not a valid Roman numeral")

    # Check for valid characters and reject lowercase/whitespace
    if not isinstance(s, str):
        raise ValueError("Input must be a string")

    valid_chars = set("IVXLCDM")
    for ch in s:
        if ch not in valid_chars:
            raise ValueError(f"Invalid character '{ch}' in Roman numeral")

    # Define values and valid subtractive forms
    values = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
    subtractive_pairs = {
        ('I', 'V'): 4,
        ('I', 'X'): 9,
        ('X', 'L'): 40,
        ('X', 'C'): 90,
        ('C', 'D'): 400,
        ('C', 'M'): 900,
    }

    # Track consecutive occurrences of each symbol
    consecutive = {}
    # Track which subtractive pairs have been used
    used_subtractive = set()

    i = 0
    result = 0
    n = len(s)

    while i < n:
        current = s[i]

        # Check consecutive repetition (at most 3 times)
        if current not in consecutive:
            consecutive[current] = 0
        consecutive[current] += 1
        if consecutive[current] > 3:
            raise ValueError(f"Invalid Roman numeral: '{current}' appears more than 3 times consecutively")

        # Check for subtractive pattern
        if i + 1 < n:
            next_char = s[i + 1]
            pair = (current, next_char)

            if pair in subtractive_pairs:
                # Check that a subtractive pair is only preceded by symbols >= the larger symbol
                if i > 0:
                    prev_char = s[i - 1]
                    prev_val = values[prev_char]
                    larger_val = values[next_char]
                    if prev_val < larger_val:
                        raise ValueError(f"Invalid Roman numeral: invalid subtractive pattern")

                # Check for double subtractive (e.g., IX is 9, but IXL would be invalid)
                if i + 2 < n and values[next_char] < values.get(s[i + 2], 0):
                    raise ValueError(f"Invalid Roman numeral: invalid subtractive pattern")

                # Check that this subtractive form hasn't been used more than once
                if pair in used_subtractive:
                    raise ValueError(f"Invalid Roman numeral: subtractive form '{current}{next_char}' appears more than once")
                used_subtractive.add(pair)

                # Subtractive forms cannot have the same symbol repeated after
                if i + 2 < n and s[i + 2] == current:
                    raise ValueError(f"Invalid Roman numeral: invalid pattern after subtractive form")

                # Check that smaller symbol can only appear before the next two larger symbols
                # I can only appear before V or X
                # X can only appear before L or C
                # C can only appear before D or M
                valid_next_for = {
                    'I': {'V', 'X'},
                    'X': {'L', 'C'},
                    'C': {'D', 'M'},
                    'V': set(),
                    'L': set(),
                    'D': set(),
                    'M': set(),
                }
                if next_char not in valid_next_for[current]:
                    raise ValueError(f"Invalid Roman numeral: invalid subtractive combination '{current}{next_char}'")

                result += subtractive_pairs[pair]
                i += 2
                continue

        # Check ordering: values should be non-increasing (except for subtractive)
        if i > 0:
            prev = s[i - 1]
            prev_val = values[prev]
            curr_val = values[current]
            # If previous was part of a subtractive pair, it's already handled
            if i >= 2:
                prev_prev = s[i - 2]
                if (prev_prev, prev) in subtractive_pairs:
                    # After a subtractive pair, current must be less than or equal to prev_prev
                    if values[prev_prev] < curr_val:
                        raise ValueError(f"Invalid Roman numeral: values not in correct order")
                else:
                    if curr_val > prev_val:
                        raise ValueError(f"Invalid Roman numeral: values not in correct order")
            else:
                if curr_val > prev_val:
                    raise ValueError(f"Invalid Roman numeral: values not in correct order")

        # V, L, D can never appear consecutively (they're 5x powers of 10)
        if current in ('V', 'L', 'D'):
            if i > 0 and s[i - 1] == current:
                raise ValueError(f"Invalid Roman numeral: '{current}' cannot appear consecutively")

        result += values[current]
        i += 1

    # Final check: result must be <= 3999
    if result > 3999:
        raise ValueError("Roman numeral exceeds maximum value of 3999")

    return result