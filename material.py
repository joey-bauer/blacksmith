class Material:
    RARITIES = (
        "Basic",
        "Common",
        "Rare",
        "Mythic"
    )

    QUALITIES = (
        "Poor",
        "Common",
        "Uncommon",
        "Rare",
        "Epic",
        "Legendary"
    )

    def __init__(
        self,
        name,
        rarity,
        base_price,
        description="",
        quality_bonus=0,
        minimum_quality="Poor"
    ):
        if rarity not in self.RARITIES:
            raise ValueError("Invalid material rarity.")

        if type(base_price) is not int or base_price<= 0:
            raise ValueError("Base price must be a positive integer.")

        if type(quality_bonus) is not int or quality_bonus < 0:
            raise ValueError("Quality bonus must be a non-negative integer.")

        if minimum_quality not in self.QUALITIES:
            raise ValueError("Invalid minimum weapon quality.")

        self._name = name
        self._rarity = rarity
        self._base_price = base_price
        self._description = description
        self._quality_bonus = quality_bonus
        self._minimum_quality = minimum_quality

    def __str__(self):
        return (
            f"{self._name} | "
            f"Rarity: {self._rarity} | "
            f"base Price: {self._base_price} gold"
        )

    @property
    def name(self):
        return self._name

    @property
    def rarity(self):
        return self._rarity

    @property
    def base_price(self):
        return self._base_price

    @property
    def description(self):
        return self._description

    @property
    def quality_bonus(self):
        return self._quality_bonus

    @property
    def minimum_quality(self):
        return self._minimum_quality
