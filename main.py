#!/usr/bin/env python3
"""Write a short kitchen-perfumery recipe to /output/entry.txt."""
import os

ENTRY = """Blue Kitchen Perfume (inspired-by, 100 g)
Essential oils, 10.0 g total:
Top: lemon 2.4 g, mint 0.5 g.
Heart: grapefruit 2.0 g, ginger 0.9 g.
Base: cedarwood 1.8 g, sandalwood 1.5 g, incense 0.9 g.
Plus 90.0 g perfumer's alcohol (95%).
Method: In a clean dark-glass bottle on a 0.1 g scale, weigh the base oils first, then heart, then top, taring between additions. Swirl 30 seconds. Pour in the alcohol slowly, cap, and roll gently for 1 minute.
Macerate: Store capped in a cool, dark cupboard for 14 days, rolling once daily for the first 7 days. Rest 2 more days, then filter into a spray bottle if cloudy.
Patch test: Dab 1 drop on the inner elbow and wait 24 hours. Use only if there is no itching or redness; keep away from eyes, flame, and strong sun on sprayed skin.
"""


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
