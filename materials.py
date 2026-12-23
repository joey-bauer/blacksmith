from material import Material

MATERIALS = {
    # ====================
    # BASIC MATERIALS
    # ====================

    "Wood": Material(
        name="Wood",
        rarity="Basic",
        base_price=2,
        description="Common timber used for weapon handles."
    ),

    "Coal": Material(
        name="Coal",
        rarity="Basic",
        base_price=1,
        description="A common fuel used to heat the forge."
    ),

    "Leather": Material(
        name="Leather",
        rarity="Basic",
        base_price=3,
        description="Flexible material used for grips and bindings."
    ),

    "Hardwood": Material(
        name="Hardwood",
        rarity="Basic",
        base_price=3,
        description="Dense timber used for durable weapon handles."
    ),

    "Copper": Material(
        name="Copper",
        rarity="Basic",
        base_price=2,
        description="A soft metal used in alloys and decoration."
    ),

    "Tin": Material(
        name="Tin",
        rarity="Basic",
        base_price=2,
        description="A soft metal commonly combined with copper."
    ),

    # ====================
    # COMMON MATERIALS
    # ====================

    "Bronze": Material(
        name="Bronze",
        rarity="Common",
        base_price=3,
        description="An inexpensive alloy of copper and tin."
    ),

    "Iron": Material(
        name="Iron",
        rarity="Common",
        base_price=4,
        description="A reliable metal used throughout the lands."
    ),

    "Steel": Material(
        name="Steel",
        rarity="Common",
        base_price=8,
        description="A refined metal favored by professional smiths.",
        quality_bonus=2
    ),

    "Orcish Steel": Material(
        name="Orcish Steel",
        rarity="Common",
        base_price=12,
        description="A heavy, durable metal forged by orcish clans.",
        quality_bonus=3
    ),

    "Silver": Material(
        name="Silver",
        rarity="Common",
        base_price=20,
        description="A precious metal favored by monster hunters.",
        quality_bonus=3
    ),

    "Tempered Steel": Material(
        name="Tempered Steel",
        rarity="Common",
        base_price=20,
        description="Steel strengthened through careful heat treatment.",
        quality_bonus=5,
        minimum_quality="Common"
    ),

    # ====================
    # RARE MATERIALS
    # ====================

    "Elven Silver": Material(
        name="Elven Silver",
        rarity="Rare",
        base_price=50,
        description="An elegant magical metal refined by elven smiths.",
        quality_bonus=15,
        minimum_quality="Rare"
    ),

    "Dwarvish Steel": Material(
        name="Dwarvish Steel",
        rarity="Rare",
        base_price=50,
        description="An expectionally durable metal forged under the mountains.",
        quality_bonus=12,
        minimum_quality="Uncommon"
    ),

    "Obsidian": Material(
        name="Obsidian",
        rarity="Rare",
        base_price=35,
        description="Dark volcanic glass capable of forming sharp edges.",
        quality_bonus=5
    ),

    "Moonstone": Material(
        name="Moonstone",
        rarity="Rare",
        base_price=60,
        description="A mysterious gemstone that glows in response to moonlight.",
        quality_bonus=10,
        minimum_quality="Uncommon"
    ),

    "Wyvern Bone": Material(
        name="Wyvern Bone",
        rarity="Rare",
        base_price=55,
        description="Lightweight but remarkably strong bone harvested from wyverns.",
        quality_bonus=8,
        minimum_quality="Common"
    ),

    # ====================
    # MYTHIC MATERIALS
    # ====================

    "Mithril": Material(
        name="Mithril",
        rarity="Mythic",
        base_price=150,
        description="A brilliant metal prized for its strength, lightness, and versatility."
        quality_bonus=18,
        minimum_quality="Rare"
    ),

    "Dragonsteel": Material(
        name="Dragonsteel",
        rarity="Mythic",
        base_price=250,
        description="An extraordinary metal imbued with the strength and essance of dragons."quality_bonus=,
        quality_bonus=20,
        minimum_quality="Epic"
    ),

    "Runestone": Material(
        name="Runestone",
        rarity="Mythic",
        base_price=175,
        description="An ancient stone containing powerful magical inscriptions.",
        quality_bonus=18,
        minimum_quality="Rare"
    ),

    "Starsteel": Material(
        name="Starsteel",
        rarity="Mythic",
        base_price=300,
        description="A celestial metal recovered from a fallen star.",
        quality_bonus=25,
        minimum_quality="Epic"
    )
}