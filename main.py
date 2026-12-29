"""Write the one-line entry for the perfect-pancakes bounty.

Standard library only, no network, deterministic.
"""

import os

# Why this line: it keeps the full working recipe -- exact leavening and
# buttermilk ratios, the 10-minute rest, and the bubble-pop flip cue -- in
# cooking order, and ends with folding in whipped whites, the one extra
# step that actually makes pancakes fluffy rather than just thick.
LINE = "Whisk 2 cups flour, 2 tsp baking powder, 1/2 tsp soda, salt, 1 1/2 cups buttermilk, 2 eggs; rest 10 min, fry on medium buttered pan, flip when bubbles pop, edges set; fold in whipped whites."


def save_line_to(directory):
    """Write LINE plus one trailing newline into directory/entry.txt."""
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


def main():
    try:
        save_line_to("/output")
    except OSError:
        # /output is not writable here; fall back to a local output folder.
        save_line_to("output")


if __name__ == "__main__":
    main()
