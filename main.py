"""Write the one-line ramen recipe to the scorer's output file."""

import os
from pathlib import Path

RECIPE = (
    "Simmer 500ml chicken stock, ginger and shiitake 10 minutes, whisk in "
    "miso, soy and sesame tare, boil fresh noodles 90 seconds, top with "
    "jammy egg and scallion, grating frozen lemon zest over steam."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
