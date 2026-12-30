from blacksmith import Blacksmith
from recipes import RECIPES

player = Blacksmith("Test Blacksmith")
recipe = RECIPES["Steel Dagger"]

# Give the player enough experience to reach level 6.
player.gain_experience(1500)

# Give the player the required materials.
for material, quantity in recipe.required_materials.items():
    player.inventory.add_material(material, quantity)

print(f"Player Level: {player.level}")
print(f"Forge Level: {player.forge.level}")
print(f"Can forge: {player.can_forge(recipe)}")

# Give the player enough gold to upgrade.
player.earn_gold(250)
player.upgrade_forge()

print("\nAfter upgrading:")
print(f"Forge Level: {player.forge.level}")
print(f"Can Forge: {player.can_forge(recipe)}")