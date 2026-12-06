from weapon import Weapon

class Inventory:

    def __init__(self):
        self._materials = {}
        self._weapons = []

    def __str__(self):
        output = f"{' INVENTORY ':=^40}\n"
        output += "Materials:\n"

        if not self._materials:
            output += "  No materials\n"
        else:
            for material, quantity in self._materials.items():
                output += f"  {material:<20}{quantity:>5}\n"

        output += "\nWeapons:\n"

        if not self._weapons:
            output += "  No weapons\n"
        else:
            for weapon in self._weapons:
                output += f"  {weapon}\n"

        output += "=" * 40
        return output

    @property
    def materials(self):
        return self._materials.copy()

    @property
    def weapons(self):
        return self._weapons.copy()

    def get_material_quantity(self, material):
        return self._materials.get(material, 0)

    def add_material(self, material, quantity):
        if type(quantity) is not int or quantity <= 0:
            raise ValueError("Quantity must be a positive integer.")

        self._materials[material] = (
            self.get_material_quantity(material) + quantity
        )

    def has_material(self, material, quantity):
        if type(quantity) is not int or quantity <= 0:
            raise ValueError("Quantity must be a positive integer.")

        return self.get_material_quantity(material) >= quantity

    def remove_material(self, material, quantity):
        if not self.has_material(material, quantity):
            return False

        self._materials[material] -= quantity

        if self._materials[material] == 0:
            del self._materials[material]

        return True

    def add_weapon(self, weapon):
        if not isinstance(weapon, Weapon):
            raise TypeError("Item must be a Weapon object.")
        self._weapons.append(weapon)

    def has_weapon(self, weapon):
        return weapon in self._weapons

    def remove_weapon(self, weapon):
        if not self.has_weapon(weapon):
            return False
        self._weapons.remove(weapon)
        return True