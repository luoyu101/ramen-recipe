# Write the ramen recipe entry.
import os
from pathlib import Path

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(
    "Simmer 500ml chicken stock with ginger and mushrooms, whisk in 1 tbsp miso and 2 tsp soy, cook fresh ramen 90 seconds, top with a 6-minute egg and scallions, and finish with brown-butter chili oil.\n",
    encoding="utf-8",
)
