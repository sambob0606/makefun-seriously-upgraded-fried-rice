from pathlib import Path

RECIPE = """Smoky Salted-Yolk Fried Rice (2 servings)
400g cold cooked jasmine rice, loosened.
Sauce: 1 Tbsp soy, 1 tsp dark soy, 2 tsp oyster sauce, 1 tsp sugar, 1/2 tsp white pepper, 1 tsp sesame oil.
Protein: 120g chicken thigh; 1 crumbled salted yolk.
Veg: 80g peas, 60g carrot, 3 scallions (whites/greens apart).
Egg: 2 beaten, pinch salt. Aromatics: 2 Tbsp oil, 15g ginger, 2 garlic cloves, 1 shallot, 1/2 tsp chilli.
1. High wok 1 min; 1 Tbsp oil, chicken 3 min till golden; remove.
2. Medium-high: rest of oil, shallot/ginger/garlic/scallion whites 30s; yolk 20s till sandy.
3. Egg 20s just set; rice spread flat, undisturbed 60s, toss 2 min high.
4. Carrot/peas 1 min; sauce round hot edge, toss 30s; chicken 30s; greens/chilli on top.
Variations: 1) 120g prawns + 1 tsp fish sauce, 90s. 2) Vegan: 150g tofu + 100g mushrooms, 1 tsp miso in sauce.
Tips: 1. Cold dry rice, loosened. 2. Hot uncrowded wok; leave rice still to toast smoky. 3. Sauce late at edge, not a puddle: grains separate, never soggy."""

def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(RECIPE, encoding="utf-8")

if __name__ == "__main__":
    main()
