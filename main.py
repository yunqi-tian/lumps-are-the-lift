"""Write the pancake recipe to the configured output directory."""

import os
from pathlib import Path


# The flour-to-milk ratio keeps batter pourable; baking powder lifts it, resting hydrates it, medium heat sets it, bubbles cue the flip, and lumps preserve the lift.
LINE = "Whisk 125g flour, 5g baking powder, 10g sugar, 2g salt with 180ml milk, 1 egg, 15g butter; leave lumpy, rest 10 min, fry 60ml pools on medium 2 min till bubbles pop, flip once: lumps are the lift."
assert 1 <= len(LINE) <= 200

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
output_file = output_dir / "entry.txt"
output_file.write_text(LINE + "\n", encoding="utf-8")
output_file.chmod(0o644)
