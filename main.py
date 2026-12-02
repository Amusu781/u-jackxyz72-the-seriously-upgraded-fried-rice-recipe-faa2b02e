#!/usr/bin/env python3
"""Build the make.fun entry: one seriously upgraded fried rice recipe.

Writes the complete recipe text to <OUT>/entry.txt, where OUT comes from
the MAKEFUN_OUT environment variable or defaults to /output.
Gate (RULES.txt): entry.txt must be UTF-8 text of 1 to 1000 characters,
not only white space.
"""

import os
import shutil

OUT = os.environ.get("MAKEFUN_OUT", "/output")

RECIPE = """SMOKY WOK-HEI FRIED RICE
400 g cold day-old rice (2).
SAUCE: 1 tbsp light soy, 1 tsp dark soy, 1 tsp oyster sauce, 1 tsp Shaoxing,
1/2 tsp sugar, 1/4 tsp white pepper.
PROTEIN: 150 g diced chicken, in 1 tsp soy + 1 tsp cornflour.
VEG: 80 g peas, 80 g sweetcorn, 2 spring onions.
EGG: 2 eggs, beaten, pinch of salt.
AROMATICS: 3 garlic cloves, 1 tsp ginger, 1 tbsp chilli crisp.
1. Wok, max heat, 1 min till smoking. 1 tbsp oil; fry chicken 2 min.
Remove.
2. 1 tbsp oil; garlic, ginger 20 sec. Sauce in - hisses, caramelises
30 sec till syrupy.
3. Add rice; toss 2 min on high heat till crackling and smoky.
4. Push rice aside; egg in, scramble 30 sec, fold into ribbons.
5. Return chicken, peas, corn; toss 1 min. Off heat, add spring onions,
chilli crisp.
VARIATIONS: Prawn & pineapple - 150 g prawns + 80 g pineapple. Shiitake -
150 g shiitake, extra oyster sauce.
TIPS: (1) Day-old rice, aired 10 min. (2) Never crowd the wok - fry, don't
steam. (3) Sauce first, rice second: wet rice is soggy.
"""


def main():
    os.makedirs(OUT, exist_ok=True)
    # Clear only the contents of OUT, never OUT itself.
    for name in os.listdir(OUT):
        path = os.path.join(OUT, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)

    text = RECIPE.strip() + "\n"
    assert text.strip(), "recipe must not be blank"
    assert 1 <= len(text) <= 1000, f"recipe is {len(text)} chars, must be 1-1000"
    text.encode("utf-8")

    with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)

    print(f"Wrote entry.txt: {len(text)} characters")


if __name__ == "__main__":
    main()
