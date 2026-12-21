class Forge:

    FORGE_TIERS = {
        1: {
            "name": "Apprentice Forge",
            "cost": 0,
            "quality_bonus": 0
        },
        2: {
            "name": "Improved Forge",
            "cost": 250,
            "quality_bonus": 5
        },
        3: {
            "name": "Artisan Forge",
            "cost": 750,
            "quality_bonus": 10
        },
        4: {
            "name": "Legendary Forge",
            "cost": 5000,
            "quality_bonus": 20
        }
    }

    def __init__(self):
        self._level = 1

    def __str__(self):
        return (
            f"{' FORGE ':=^40}\n"
            f"Name: {self.name}\n"
            f"Level: {self.level}\n"
            f"Quality Bonus: {self.quality_bonus}\n"
            f"{'=' * 40}"
        )

    @property
    def level(self):
        return self._level

    @property
    def name(self):
        return self.FORGE_TIERS[self._level]["name"]

    @property
    def quality_bonus(self):
        return self.FORGE_TIERS[self._level]["quality_bonus"]

    @property
    def max_level(self):
        return max(self.FORGE_TIERS)

    @property
    def upgrade_cost(self):
        if self._level >= self.max_level:
            return None
        return self.FORGE_TIERS[self._level + 1]["cost"]

    def upgrade(self):
        if self._level >= self.max_level:
            return False

        self._level += 1
        return True