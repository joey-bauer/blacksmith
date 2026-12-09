from recipe import Recipe

RECIPES = {
    "Iron Dagger": Recipe(
        name="Iron Dagger",
        weapon_type="Dagger",
        material="Iron",
        base_value=15,
        required_materials={"Iron": 1, "Wood": 2, "Coal": 1}
    ),
    "Iron Sword": Recipe(
        name="Iron Sword",
        weapon_type="Sword",
        material="Iron",
        base_value=30,
        required_materials={"Iron": 3, "Wood": 2, "Coal": 2}
    ),
    "Iron Axe": Recipe(
        name="Iron Axe",
        weapon_type="Axe",
        material="Iron",
        base_value=35,
        required_materials={"Iron": 3, "Wood": 2, "Coal": 2}
    ),
    "Iron Warhammer": Recipe(
        name="Iron Warhammer",
        weapon_type="Warhammer",
        material="Iron",
        base_value=55,
        required_materials={"Iron": 5, "Wood": 2, "Coal": 3}
    ),
    "Iron Greatsword": Recipe(
        name="Iron Greatsword",
        weapon_type="Greatsword",
        material="Iron",
        base_value=70,
        required_materials={"Iron": 6, "Wood": 2, "Coal": 4}
    )
}