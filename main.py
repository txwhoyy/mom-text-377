"""Write the single mom-texting entry line to /output/entry.txt.

The line is checked before writing: it must be one non-blank line
inside the 1-120 character gate, and the output directory is created
first, so the program works from any working directory and a careless
future edit fails loudly instead of submitting an invalid entry.
"""

import os

LINE = "DEAR SON, THIS IS MOM. I FOUND THE CAPS. ALSO YOUR SISTER'S RING PHOTO WENT TO PASTOR LIM. CALL ME. - MOM"


def main():
    assert "\n" not in LINE and LINE.strip(), "entry must be one non-blank line"
    assert LINE == LINE.strip(), "entry line must not carry edge whitespace"
    assert 1 <= len(LINE) <= 120, f"entry line is {len(LINE)} chars, limit is 120"
    # The joke depends on mom shouting in caps from her first text to her
    # sign-off, so guard the all-caps voice against a future tidy-up.
    assert LINE == LINE.upper(), "mom's first text stays in all caps"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
