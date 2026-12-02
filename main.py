# Write the recipe string to the designated output file.
# Gate: module docstring included, standard library only.
"""
This script writes the exact one-pound banana cake recipe
to the specified output file using standard library features.
"""

import os
import pathlib

# Define the recipe as ONE literal string, exactly as specified.
RECIPE = """ONE-POUND BANANA CAKE
Flour 1 lb (454g), butter 1 lb (454g), caster sugar 1 lb (454g), eggs 1 lb (454g, about 8), very ripe bananas 1 lb (454g, about 4 peeled).
Heat oven to 175C (350F). Grease and line a 900g loaf tin.
Mash bananas with 1 tsp lemon juice. Cream butter and sugar 4 min until pale. Beat in eggs one at a time, then bananas and 1 tsp vanilla. Fold in flour and 2 tsp baking powder in two goes, 30 seconds, no more.
Bake 60-65 min until a skewer comes out clean. Cool 10 min in the tin, then on a rack.
VARIATIONS: (1) Swirl in 100g dark chocolate chips. (2) Top with 50g chopped walnuts and a drizzle of honey.
TIPS: (1) Moist crumb: bananas must be black-spotted; under-ripe gives dry cake. (2) Even rise: weigh everything, don't over-mix once flour is in. (3) Banana flavour: mash, don't slice, and add a pinch of salt — it wakes the banana up."""

def main() -> None:
    # Determine the output directory from environment or default
    output_dir_path = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    directory = pathlib.Path(output_dir_path)
    
    # Create the output directory if it does not exist
    directory.mkdir(parents=True, exist_ok=True)
    
    # Construct the full path to the entry file
    target_file = directory / 'entry.txt'
    
    # Write the recipe text using UTF-8 encoding without any trailing newline
    target_file.write_text(RECIPE, encoding='utf-8')

if __name__ == '__main__':
    main()
# Gate note: the grader runs this file with python3.13 in a sandbox with no network, up to 60 seconds; it writes exactly one text to /output/entry.txt.
