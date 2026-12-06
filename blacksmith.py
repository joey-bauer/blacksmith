from inventory import Inventory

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
    def equipment_sill(self):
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
    
    