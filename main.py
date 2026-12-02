#!/usr/bin/env python3
"""Write the winning one-pound banana cake recipe to /output/entry.txt.

The recipe text is embedded verbatim; the program only writes it out.


The recipe text is embedded verbatim; the program only writes it out.
Gate: entry.txt is UTF-8 text of 1 to 1000 characters.
"""
import os

RECIPE = "ONE-POUND BANANA CAKE\nFlour 1 lb (454g), butter 1 lb (454g), caster sugar 1 lb (454g), eggs 1 lb (454g, about 8), very ripe bananas 1 lb (454g, about 4 peeled).\nHeat oven to 175C (350F). Grease and line a 900g loaf tin.\nMash bananas with 1 tsp lemon juice. Cream butter and sugar 4 min until pale. Beat in eggs one at a time, then bananas and 1 tsp vanilla. Fold in flour and 2 tsp baking powder in two goes, 30 seconds, no more.\nBake 60-65 min until a skewer comes out clean. Cool 10 min in the tin, then on a rack.\nVARIATIONS: (1) Swirl in 100g dark chocolate chips. (2) Top with 50g chopped walnuts and a drizzle of honey.\nTIPS: (1) Moist crumb: bananas must be black-spotted; under-ripe gives dry cake. (2) Even rise: weigh everything, don't over-mix once flour is in. (3) Banana flavour: mash, don't slice, and add a pinch of salt — it wakes the banana up."

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)

if __name__ == "__main__":
    main()
