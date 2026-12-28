"""One-line recipe for perfect fluffy pancakes, cookable as written.

Revised after a local run: ratio, leavening, rest, heat and bubble cue all
fit inside 200 characters once the whipped-white trick replaced the garnish.
Verified locally: 179 characters, inside the 200-character cap.
"""

import os

LINE = "Whisk 1 cup flour, 2 tsp baking powder, ½ tsp soda, 1 tbsp sugar, ¾ cup buttermilk, yolk; rest 10 min, fold in whipped white, buttered medium-low pan, flip when bubbles stay open."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
