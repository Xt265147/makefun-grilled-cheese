"""Grilled cheese: low, slow, lacy edges."""

from pathlib import Path

line = "Mayo thick white bread outside, grated cheddar-mozzarella and mustard inside, cook low 3-4 min a side under a lid \u2014 trick: cheese to the edges for a lacy crisp skirt."
out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(line + "\n", encoding="utf-8")
