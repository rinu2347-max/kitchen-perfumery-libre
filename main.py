#!/usr/bin/env python3
"""Kitchen Perfumery Libre: inspired-by recipe entry.

Prints the entry and writes it to ``entry.txt`` in the output
directory (``$MAKEFUN_OUTPUT_DIR``, or ``/output`` by default).
Standard library only; no network, no input.
"""

import os
from pathlib import Path

ENTRY = "Lavender Laundry at Golden Hour — an original 100g eau de parfum inspired by the lavender / orange-blossom / vanilla / musk idea, not a copy of any formula.\n\nWeigh into a clean amber bottle: perfumer's alcohol 78.0g; lavender essential oil 4.0g; lavandin 1.5g; clary sage 1.0g; bergamot FCF 2.0g; petitgrain 1.5g; neroli 0.8g; orange blossom absolute 10% dilution 2.0g; jasmine sambac absolute 10% 1.0g; ylang-ylang complete 0.7g; vanilla oleoresin 10% 3.0g; tonka bean absolute 10% 1.5g; ambrette seed CO2 0.5g; white musk accord (galaxolide-type, pre-diluted) 2.0g; benzoin resinoid 10% 0.5g. Total: 100.0g.\n\nMethod: add resins and absolutes first, then florals, then citrus/herbals, alcohol last. Cap, shake 30 seconds, macerate 14 days in the dark, shaking daily for the first week. Cold-filter through a coffee filter if cloudy; rest 48 hours before bottling. If it smells sharp on day 1, wait — lavender and citrus settle into the vanilla by week two.\n\nWear test: 2 sprays, expect a clean lavender opening, a bright orange-blossom heart at 20 minutes, and a soft vanilla-musk drydown at 4-6 hours. Too soapy? Cut lavandin to 1.0g and add 0.5g alcohol. Too sweet? Halve the vanilla dilution and add 0.5g petitgrain. Fades fast? Add 0.5g benzoin dilution, remove 0.5g alcohol.\n\nSafety: patch-test first, keep away from eyes/flames, do not use on broken skin, check IFRA limits for your exact materials before selling or gifting."


# Gram weights in the order the recipe lists them, alcohol first.
BATCH_GRAMS = (
    78.0, 4.0, 1.5, 1.0, 2.0, 1.5, 0.8, 2.0,
    1.0, 0.7, 3.0, 1.5, 0.5, 2.0, 0.5,
)


def validate_batch() -> None:
    """The weighed ingredients must add up to the 100g batch."""
    total = round(sum(BATCH_GRAMS), 1)
    assert total == 100.0, f"batch must total 100.0g, got {total}g"
    assert all(weight > 0 for weight in BATCH_GRAMS)
    assert len(BATCH_GRAMS) == 15, "recipe lists fifteen ingredients"


def validate_entry() -> None:
    """The entry stays inside the brief: short, complete, safe."""
    paragraphs = [part for part in ENTRY.split("\n\n") if part.strip()]
    assert len(paragraphs) == 5, "title, weights, method, wear, safety"
    assert "patch-test" in ENTRY, "safety note must stay in"
    assert "macerate 14 days" in ENTRY, "resting time must stay in"


def main() -> None:
    """Print the entry and save it for the grader."""
    words = len(ENTRY.split())
    assert ENTRY and words <= 300, f"entry must be at most 300 words, got {words}"
    assert "100.0g" in ENTRY, "batch total must be stated"
    validate_batch()
    validate_entry()
    print(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        # Read-only output dir (local run): keep the file beside the caller.
        Path("entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
