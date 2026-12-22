"""one plain egg upgraded with one smart addition, under 180 chars, plain text."""
from pathlib import Path

ENTRY = "Fry the egg in chili crisp, slide it onto yesterday's rice, and let the runny yolk do the sauce work: one egg, breakfast that tastes like you planned it."
OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 179
MUST = ['egg', 'chili crisp', 'rice']


def validate(text: str) -> str:
    if "\n" in text:
        raise ValueError("entry must be one line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    for term in MUST:
        if term.lower() not in text.lower():
            raise ValueError(f"entry must mention {term}")
    if "http" in text or "#" in text:
        raise ValueError("no URLs or hashtags")
    if len(text.split()) < 10:
        raise ValueError('entry too short to describe the upgrade')
    if text.count('.') != 1:
        raise ValueError('entry must be exactly one sentence')
    if text != text.strip():
        raise ValueError("no padding whitespace")
    return text


def main() -> None:
    final = validate(ENTRY)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(final + "\n", encoding="utf-8")
    print(f"egg-upgrade ready final ({len(final)} chars): {final}")


if __name__ == "__main__":
    main()
