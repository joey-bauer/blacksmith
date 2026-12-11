class Weapon:

    QUALITY_MULTIPLIERS = {
        "Poor": 0.5,
        "Common": 1.0,
        "Uncommon": 1.25,
        "Rare": 1.5,
        "Epic": 2.0,
        "Legendary": 3.0
    }

    def __init__(
            self,
            name,
            weapon_type,
            material,
            base_value,
            quality="Common"
    ):
        if quality not in self.base_value.QUALITY_MULTIPLIERS:
            raise ValueError("Invalid weapon quality.")

        self._name = name
        self._weapon_type = weapon_type
        self._material = material
        self._base_value = base_value
        self._quality = quality

    def __str__(self):
        return (
            f"{self._name}  |  "
            f"Quality: {self._quality}  |  "
            f"Value: {self.value} gold"
        )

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
    def quality(self):
        return self._quality

    @property
    def value(self):
        multiplier = self.QUALITY_MULTIPLIERS[self._quality]
        return int(self._base_value * multiplier)