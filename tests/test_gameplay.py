import unittest

from blacksmith import Blacksmith
from market import Market
from recipes import RECIPES

class TestGameplay(unittest.TestCase):

    def setUp(self):
        self.player = Blacksmith("Test Blacksmith")
        self.market = Market()

    def test_buy_material(self):
        result = self.market.buy_material(
            self.player, "Iron", 5
        )

        self.assertTrue(result)
        self.assertEqual(self.player.gold, 80)
        self.assertEqual(
            self.player.inventory.get_material_quantity("Iron"),
            5
        )

    def test_insufficient_gold(self):
        result = self.market.buy_material(
            self.player, "Iron", 100
        )

        self.assertFalse(result)
        self.assertEqual(self.player.gold, 100)
        self.assertEqual(
            self.player.inventory.get_material_quantity("Iron"),
            0
        )

    def test_forge_weapon(self):
        recipe = RECIPES["Iron Dagger"]

        for material, quantity in recipe.required_materials.items():
            self.player.inventory.add_material(material, quantity)

        weapon = self.player.forge_weapon(recipe)

        self.assertIsNotNone(weapon)
        self.assertEqual(weapon.name, "Iron Dagger")
        self.assertEqual(len(self.player.inventory.weapons), 1)
        self.assertEqual(self.player.inventory.materials, {})
        self.assertGreater(self.player.experience, 0)

    def test_missing_materials(self):
        recipe = RECIPES["Iron Dagger"]

        weapon = self.player.forge_weapon(recipe)

        self.assertIsNone(weapon)
        self.assertEqual(len(self.player.inventory.weapons), 0)
        self.assertEqual(self.player.experience, 0)

    def test_sell_weapon(self):
        recipe = RECIPES["Iron Dagger"]
        weapon = recipe.create_weapon("Common")

        self.player.inventory.add_weapon(weapon)

        result = self.market.sell_weapon(self.player, weapon)

        self.assertTrue(result)
        self.assertEqual(self.player.gold, 115)
        self.assertEqual(len(self.player.inventory.weapons), 0)

    def test_level_up(self):
        self.player.gain_experience(100)

        self.assertEqual(self.player.level, 2)
        self.assertEqual(self.player.experience, 0)
        self.assertEqual(self.player.smithing_skill, 2)

    def test_forge_upgrade(self):
        self.player.earn_gold(150)

        result = self.player.upgrade_forge()

        self.assertTrue(result)
        self.assertEqual(self.player.forge.level, 2)
        self.assertEqual(self.player.gold, 0)


if __name__ == "__main__":
    unittest.main()