import random

from inventory import Inventory
from recipe import Recipe  
from forge import Forge
from materials import MATERIALS

class Blacksmith:

    EXPERIENCE_MULTIPLIERS = {
        "Poor": 0.75,
        "Common": 1.0,
        "Uncommon": 1.25,
        "Rare": 1.5,
        "Epic": 2.0,
        "Legendary": 3.0
    }

    def __init__(self, name):
        self._name = name
        self._gold = 100
        self._level = 1
        self._experience = 0
        self._smithing_skill = 1
        self._inventory = Inventory()
        self._forge = Forge()

    def __str__(self):
        return (  
            f"{' BLACKSMITH ':=^40}\n"
            f"Name:           {self._name}\n"
            f"Gold:           {self._gold}\n"
            f"Level:          {self._level}\n"
            f"Experience:     {self._experience}/{self.experience_to_next_level} XP\n"
            f"Smithing Skill: {self._smithing_skill}\n"
            f"Equipment Skill:{self.equipment_skill}\n"
            f"Forge:          {self._forge.name}\n"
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
    def experience_to_next_level(self):
        return self._level * 100

    @property
    def smithing_skill(self):
        return self._smithing_skill

    @property
    def equipment_skill(self):
        return self._forge.level

    @property
    def inventory(self):
        return self._inventory

    @property
    def forge(self):
        return self._forge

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

    def gain_experience(self, amount):
        if type(amount) is not int or amount <= 0:
            raise ValueError("Experience must be a positive integer.")

        self._experience += amount

        while self._experience >= self.experience_to_next_level:
            self._experience -= self.experience_to_next_level
            self._level += 1
            self._smithing_skill += 1

    def calculate_experience(self, recipe, weapon):
        base_experience = recipe.base_experience
        multiplier = self.EXPERIENCE_MULTIPLIERS[weapon.quality]

        return int(base_experience * multiplier)
    
    def can_forge(self, recipe):
        if not isinstance(recipe, Recipe):
            raise TypeError("Recipe must be a Recipe object.")
        if self._level < recipe.required_level:
            return False
        if self._forge.level < recipe.required_forge_level:
            return False
        for material, quantity in recipe.required_materials.items():
            if not self._inventory.has_material(material, quantity):
                return False
        return True

    def determine_weapon_quality(self, recipe):
        qualities = [
            "Poor",
            "Common",
            "Uncommon",
            "Rare",
            "Epic",
            "Legendary"
        ]

        material = MATERIALS[recipe.material]

        skill_bonus = min((self._smithing_skill - 1) * 2, 20)
        equipment_bonus = self._forge.quality_bonus
        material_bonus = material.quality_bonus
        total_bonus = min(skill_bonus + equipment_bonus + material_bonus, 25)

        weights = [
            25 - total_bonus,
            50 - total_bonus,
            18 + total_bonus,
            5 + (total_bonus * 0.7),
            1.5 + (total_bonus * 0.25),
            0.5 + (total_bonus * 0.05)
        ]

        quality = random.choices(
            qualities,
            weights=weights,
            k=1
        )[0]

        if qualities.index(quality) < qualities.index(material.minimum_quality):
            quality = material.minimum_quality

        return quality

    def forge_weapon(self, recipe):
        if not self.can_forge(recipe):
            return None

        quality = self.determine_weapon_quality(recipe)
        weapon = recipe.create_weapon(quality)

        for material, quantity in recipe.required_materials.items():
            self.inventory.remove_material(material, quantity)

        self._inventory.add_weapon(weapon)

        experience = self.calculate_experience(recipe, weapon)
        self.gain_experience(experience)

        return weapon

    def upgrade_forge(self):
        cost = self._forge.upgrade_cost

        if cost is None:
            return False

        if not self.spend_gold(cost):
            return False

        self._forge.upgrade()

        return True