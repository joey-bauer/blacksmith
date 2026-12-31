from weapon import Weapon

class Recipe:
    def __init__(
            self,
            name,
            weapon_type,
            material,
            base_value,
            required_materials,
            required_level=1,
            base_experience=10,
            required_forge_level=1,
            crafting_duration=30
    ):
        if type(crafting_duration) is not int or crafting_duration <= 0:
            raise ValueError("Crafting duration must be a positive integer.")
        
        self._name = name
        self._weapon_type = weapon_type
        self._material = material
        self._base_value = base_value
        self._required_materials = required_materials.copy()
        self._required_level = required_level
        self._base_experience = base_experience
        self._required_forge_level = required_forge_level
        self._crafting_duration = crafting_duration

    def __str__(self):
        output = f"{self._name} Recipe\n"
        output += f"Required Level: {self._required_level}\n"
        output += f"Required Forge Level: {self._required_forge_level}\n"
        output += f"Crafting Time: {self._crafting_duration} minutes\n"
        output += "Required Materials:\n"

        for material, quantity in self._required_materials.items():
            output += f"  {material}: {quantity}\n"

        return output.rstrip()

    @property
    def name(self):
        return self._name

    @property
    def weapon_type(self):
        return self._weapon_type

    @property
    def material(self):
        return self._material

    @property
    def base_value(self):
        return self._base_value

    @property
    def required_materials(self):
        return self._required_materials.copy()

    @property
    def required_level(self):
        return self._required_level 

    @property
    def base_experience(self):
        return self._base_experience

    @property
    def required_forge_level(self):
        return self._required_forge_level

    @property
    def crafting_duration(self):
        return self._crafting_duration

    def create_weapon(self, quality="Common"):
        return Weapon(
            self._name,
            self._weapon_type,
            self._material,
            self._base_value,
            quality
        )