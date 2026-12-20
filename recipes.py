from recipe import Recipe

RECIPES = {
    "Iron Dagger": Recipe(
        name="Iron Dagger",
        weapon_type="Dagger",
        material="Iron",
        base_value=15,
        required_materials={"Iron": 1, "Wood": 2, "Coal": 1},
        required_level=1,
        base_experience=10
    ),
    "Iron Sword": Recipe(
        name="Iron Sword",
        weapon_type="Sword",
        material="Iron",
        base_value=30,
        required_materials={"Iron": 3, "Wood": 2, "Coal": 2},
        required_level=2,
        base_experience=20
    ),
    "Iron Axe": Recipe(
        name="Iron Axe",
        weapon_type="Axe",
        material="Iron",
        base_value=35,
        required_materials={"Iron": 3, "Wood": 2, "Coal": 2},
        required_level=3,
        base_experience=25
    ),
    "Iron Warhammer": Recipe(
        name="Iron Warhammer",
        weapon_type="Warhammer",
        material="Iron",
        base_value=55,
        required_materials={"Iron": 5, "Wood": 2, "Coal": 3},
        required_level=4,
        base_experience=35
    ),
    "Iron Greatsword": Recipe(
        name="Iron Greatsword",
        weapon_type="Greatsword",
        material="Iron",
        base_value=70,
        required_materials={"Iron": 6, "Wood": 2, "Coal": 4},
        required_level=5,
        base_experience=50
    )
}