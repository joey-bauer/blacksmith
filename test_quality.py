from blacksmith import Blacksmith
from recipe import Recipe

player = Blacksmith("Test Blacksmith")

recipe = Recipe(
    name="Dragonsteel Sword",
    weapon_type="Sword",
    material="Dragonsteel",
    base_value=500,
    required_materials={"Dragonsteel": 3}
)

results = {}

for _ in range(10000):
    quality = player.determine_weapon_quality(recipe)

    results[quality] = results.get(quality, 0) + 1

print(results)