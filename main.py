import os
from pathlib import Path


RECIPE = """Warm Grain | An original kitchen candle inspired by Mahogany Teakwood

Check each oil's safety data sheet for its flash point. Follow the supplier's candle use limits. Keep oils away from flames and sparks.

For 200 g of Golden Wax 464 soy wax, mix 12 g of candle fragrance oils (6% of wax weight).
Use 5 g mahogany, 4 g teakwood, 1.5 g cedar, 1 g lavender and 0.5 g geranium.

Measure the inside diameter of a dry 300 ml candle jar. Use the supplier's soy wax chart to choose a cotton wick for that diameter. Secure it in the center of the jar.
Melt wax in an electric double boiler to 85°C (185°F). Remove from heat. Stir in the oils gently for 2 minutes. Pour at 57°C (135°F). Keep the wick upright. Cure for 14 days.

Trim the wick to 6 mm before each burn. Burn on a level, heatproof surface away from drafts and flammables. Never leave a lit candle unattended. Limit each burn to 4 hours. The jar gets hot. Let it cool before moving. Stop when 13 mm of wax remains."""


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
