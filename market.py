from blacksmith import Blacksmith
from weapon import Weapon
from materials import MATERIALS

class Market:

    def __init__(self):
        self._available_materials = [
            name
            for name, material in MATERIALS.items()
            if material.rarity in ("Basic", "Common")
        ]

    def __str__(self):
        output = f"{' MARKET ':=^40}\n"

        for material, price in self.material_prices.items():
            output += f"{material:<20}{price:>5} gold\n"

        output += "=" * 40
        return output

    @property
    def material_prices(self):
        return {
            name: MATERIALS[name].base_price
            for name in self._available_materials
        }

    def buy_material(self, player, material, quantity):
        if not isinstance(player, Blacksmith):
            raise TypeError("Player must be a Blacksmith object.")

        if material not in self.material_prices:
            raise ValueError("Material is not available.")

        if type(quantity) is not int or quantity <= 0:
            raise ValueError("Quantity must be an integer.")

        total_cost = self.material_prices[material] * quantity

        if not player.spend_gold(total_cost):
            return False

        player.inventory.add_material(material, quantity)

        return True

    def sell_weapon(self, player, weapon):
        if not isinstance(player, Blacksmith):
            raise TypeError("Player must be a Blacksmith object.")

        if not isinstance(weapon, Weapon):
            raise TypeError("Item must be a Weapon objcet.")

        if not player.inventory.has_weapon(weapon):
            return False

        sale_value = weapon.value

        player.inventory.remove_weapon(weapon)
        player.earn_gold(sale_value)

        return True

    def sell_all_weapons(self, player):
        if not isinstance(player, Blacksmith):
            raise TypeError("Player must be a blacksmith object.")

        total_value = 0

        for weapon in player.inventory.weapons:
            if self.sell_weapon(player, weapon):
                total_value += weapon.value

        return total_value