import random

from inventory import Inventory
from recipe import Recipe  

class Blacksmith:

    def __init__(self, name):
        self._name = name
        self._gold = 100
        self._level = 1
        self._experience = 0
        self._smithing_skill = 1
        self._equipment_skill = 1
        self._inventory = Inventory()

    def __str__(self):
        return (
            f"{' BLACKSMITH ':=^40}\n"
            f"Name:           {self._name}\n"
            f"Gold:           {self._gold}\n"
            f"Level:          {self._level}\n"
            f"Experience:     {self._experience}\n"
            f"Smithing Skill: {self._smithing_skill}\n"
            f"Equipment Skill: {self._equipment_skill}\n"
            f"{'=' * 40}"
        )

    @property
    def name(self):
        return self._name

    @property
    def gold(self):
        return self._gold

    @property
    def level(self):
        return self._level

    @property
    def experience(self):
        return self._experience

    @property
    def smithing_skill(self):
        return self._smithing_skill

    @property
    def equipment_skill(self):
        return self._equipment_skill

    @property
    def inventory(self):
        return self._inventory

    def earn_gold(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive.")
        self._gold += amount

    def spend_gold(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive.")
        if amount > self._gold:
            return False
        self._gold -= amount
        return True
    
    def can_forge(self, recipe):
        if not isinstance(recipe, Recipe):
            raise TypeError("Recipe must be a Recipe object.")
        if self._level < recipe.required_level:
            return False
        for material, quantity in recipe.required_materials.items():
            if not self._inventory.has_material(material, quantity):
                return False
        return True

    def determine_weapon_quality(self):
        qualities = [
            "Poor",
            "Common",
            "Uncommon",
            "Rare",
            "Epic",
            "Legendary"
        ]

        weights = [25,  50, 18, 5, 1.5, 0.5] 

        return random.choices(
            qualities,
            weights=weights,
            k=1
        )[0]

    def forge_weapon(self, recipe):
        if not self.can_forge(recipe):
            return None
        for material, quantity in recipe.required_materials.items():
            self._inventory.remove_material(material, quantity)
        weapon = recipe.create_weapon()
        self._inventory.add_weapon(weapon)
        return weapon