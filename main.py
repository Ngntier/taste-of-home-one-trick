#!/usr/bin/env python3
"""Write the one home-recipe line this entry submits."""
import os
from pathlib import Path

DISH_AND_TRICK = (
    "Mum's tomato-egg noodles: scramble the eggs in smoking oil till "
    "the edges lace like doilies, fold through jammy tomatoes and "
    "spring onion, eat from the wok \u2014 bowls are for guests."
)


# The trick is the lace: eggs hitting properly hot oil frill at the
# edges while the centres stay soft, which is exactly the contrast
# that makes the dish read as home rather than canteen.
def serve() -> Path:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    plate = out_dir / "entry.txt"
    plate.write_text(DISH_AND_TRICK, encoding="utf-8")
    return plate


if __name__ == "__main__":
    serve()
