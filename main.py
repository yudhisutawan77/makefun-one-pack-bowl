"""One Pack, One Seriously Upgraded Bowl.

Writes the complete upgraded-instant-noodle recipe (one single 85 g pack)
to /output/entry.txt. Stdlib only, no network, no secrets.
"""

import os
import sys

ENTRY_TEXT = (
    "ONE PACK UPGRADED BOWL \u2014 1 pack instant noodles (85 g), sachet kept.\n"
    "BROTH BOOST, 500 ml water: 1 tsp soy sauce, 1 tsp sesame oil, 1 tsp peanut butter, "
    "1 tsp chilli crisp, juice 1/2 lime, 1/2 tsp sugar.\n"
    "PROTEIN: 80 g chicken thigh or 70 g prawns. VEG: 60 g bok choy, 40 g sprouts, "
    "1 spring onion. EGG: 1 large. TOPPING: 1 tbsp fried garlic + 1 tsp sesame seeds.\n"
    "COOK (10 min): 1) Boil water high; whisk in soy, sesame oil, peanut butter + sugar. "
    "2) Chicken in, medium simmer 3 min. 3) Noodles + sachet, medium-high 2 min. "
    "4) Bok choy, 1 min. 5) Soft-boil egg apart 6 min, halve. "
    "6) Off heat, add lime juice; rest 1 min. "
    "7) Bowl up: noodles, broth, sprouts, onion, egg, garlic, sesame.\n"
    "VARIATIONS: A) TOM YUM: peanut butter -> 1 tbsp tom yum paste + extra lime. "
    "B) MISO BUTTER: chilli crisp -> 1 tsp miso + 10 g butter + sweetcorn.\n"
    "TIPS: 1) Noodles 30 sec under pack time; broth finishes them. "
    "2) Pour 350 ml broth only; top up later. "
    "3) Never boil egg in the pot; yolk clouds broth."
)


def resolve_output_path():
    """Resolve where entry.txt goes.

    ENTRY_OUT (file or directory) -> MAKEFUN_OUTPUT_DIR -> /output/entry.txt
    -> cwd/entry.txt (last resort).
    """
    entry_out = os.environ.get("ENTRY_OUT", "").strip()
    if entry_out:
        if os.path.isdir(entry_out):
            return os.path.join(entry_out, "entry.txt")
        return entry_out
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    return os.path.join("/output", "entry.txt")


def write_entry(path):
    """Write ENTRY_TEXT to path, creating the parent directory if needed."""
    parent = os.path.dirname(os.path.abspath(path))
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_TEXT)
    return path


def validate_entry():
    """Self-check: entry must be UTF-8, 1-1000 chars, not only whitespace."""
    text = ENTRY_TEXT
    if not text or not text.strip():
        raise ValueError("entry text is empty or only whitespace")
    if len(text) > 1000:
        raise ValueError("entry text is %d chars, over the 1000-char gate" % len(text))
    text.encode("utf-8")
    return len(text)


def main():
    """Resolve the output path, validate the entry, write it, report it."""
    char_count = validate_entry()
    try:
        path = resolve_output_path()
    except OSError:
        path = os.path.join(os.getcwd(), "entry.txt")
    try:
        written = write_entry(path)
    except OSError:
        fallback = os.path.join(os.getcwd(), "entry.txt")
        written = write_entry(fallback)
    print("wrote %s (%d chars)" % (written, char_count))
    return 0


if __name__ == "__main__":
    sys.exit(main())
