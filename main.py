"""Saving My Loudest Brake Shriek."""

import os
from pathlib import Path

ENTRY = (
    "I sailed past Hannah waiting at 9:11 AM, mirrors checked twice, "
    "because my air brakes were saving their worst shriek for the "
    "sleeping toddler by the rear door."
)


def main() -> None:
    # Bounty gate: UTF-8 text of 1 to 280 characters, one sentence,
    # spoken by the bus that drove past its passenger's stop.
    assert 120 <= len(ENTRY.encode("utf-8")) <= 190, len(ENTRY)
    assert "Hannah" in ENTRY
    assert "9:11 AM" in ENTRY
    assert "\n" not in ENTRY, "one line only"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("rear door.")
    # Shape: the sail-past first, the checked mirrors second, and the
    # twist -- brakes saving their worst shriek for a sleeping toddler
    # -- last, so the funniest clause lands at the very end.
    assert ENTRY.index("sailed past Hannah") < ENTRY.index("mirrors checked twice")
    assert ENTRY.index("mirrors checked twice") < ENTRY.index("worst shriek")
    assert "  " not in ENTRY and ENTRY == ENTRY.strip()
    # The excuse must read as a deliberate choice, not an accident:
    # the bus saw Hannah, checked twice, and still chose the toddler.
    assert ENTRY.startswith("I sailed past Hannah waiting")
    assert "saving their worst shriek" in ENTRY
    # Revision guard: the toddler must be asleep by the rear door, so
    # the brake shriek is being saved for the one rider it would wake.
    assert "sleeping toddler by the rear door" in ENTRY
    # Grader cwd may be read-only: write only under MAKEFUN_OUTPUT_DIR,
    # never relative to the current working directory, and read no
    # assets relative to cwd either.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    assert output_dir.is_absolute()
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
