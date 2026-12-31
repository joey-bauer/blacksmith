from recipe import Recipe

RECIPES = {
    "Iron Dagger": Recipe(
        name="Iron Dagger",
        weapon_type="Dagger",
        material="Iron",
        base_value=15,
        required_materials={"Iron": 1, "Wood": 2, "Coal": 1},
        required_level=1,
        base_experience=10,
        crafting_duration=30
    ),
    "Iron Sword": Recipe(
        name="Iron Sword",
        weapon_type="Sword",
        material="Iron",
        base_value=30,
        required_materials={"Iron": 3, "Wood": 2, "Coal": 2},
        required_level=2,
        base_experience=20,
        crafting_duration=60
    ),
    "Iron Axe": Recipe(
        name="Iron Axe",
        weapon_type="Axe",
        material="Iron",
        base_value=35,
        required_materials={"Iron": 3, "Wood": 2, "Coal": 2},
        required_level=3,
        base_experience=25,
        crafting_duration=60
    ),
    "Iron Warhammer": Recipe(
        name="Iron Warhammer",
        weapon_type="Warhammer",
        material="Iron",
        base_value=55,
        required_materials={"Iron": 5, "Wood": 2, "Coal": 3},
        required_level=4,
        base_experience=35,
        crafting_duration=90
    ),
    "Iron Greatsword": Recipe(
        name="Iron Greatsword",
        weapon_type="Greatsword",
        material="Iron",
        base_value=70,
        required_materials={"Iron": 6, "Wood": 2, "Coal": 4},
        required_level=5,
        base_experience=50,
        crafting_duration=120
    ),
    "Steel Dagger": Recipe(
        name="Steel Dagger",
        weapon_type="Dagger",
        material="Steel", 
        base_value=25,
        required_materials={"Steel": 1, "Wood": 3, "Coal": 2},
        required_level=6,
        base_experience=50,
        required_forge_level=2,
        crafting_duration=30
    ),
    "Steel Sword": Recipe(
        name="Steel Sword",
        weapon_type="Sword",
        material="Steel",
        base_value=55,
        required_materials={"Steel": 3, "Wood": 4, "Coal": 3},
        required_level=7,
        base_experience=55,
        required_forge_level=2,
        crafting_duration=60
    ),
    "Steel Axe": Recipe(
        name="Steel Axe",
        weapon_type="Axe",
        material="Steel",
        base_value=65,
        required_materials={"Steel": 3, "Wood": 6, "Coal": 3},
        required_level=8,
        base_experience=60,
        required_forge_level=2,
        crafting_duration=90
    ),
    "Steel Warhammer": Recipe(
        name="Steel Warhammer",
        weapon_type="Warhammer",
        material="Steel",
        base_value=70,
        required_materials={"Steel": 4, "Wood": 6, "Coal": 3},
        required_level=8,
        base_experience=65,
        required_forge_level=2,
        crafting_duration=90
    ),
    "Steel Greatsword": Recipe(
        name="Steel Greatsword",
        weapon_type="Greatsword",
        material="Steel",
        base_value=75,
        required_materials={"Steel": 6, "Wood": 8, "Coal": 5},
        required_level=10,
        base_experience=70,
        required_forge_level=2,
        crafting_duration=120
    ),
    "Orcish Steel Shiv": Recipe(
        name="Orcish Steel Shiv",
        weapon_type="Dagger",
        material="Orcish Steel",
        base_value=50,
        required_materials={"Orcish Steel": 2, "Leather": 1, "Coal": 2},
        required_level=11,
        base_experience=75,
        required_forge_level=2,
        crafting_duration=30
    ),
    "Orcish Steel Sword": Recipe(
        name="Orcish Steel Sword",
        weapon_type="Sword",
        material="Orcish Steel",
        base_value=90,
        required_materials={"Orcish Steel": 4, "Hardwood": 2, "Leather": 1, "Coal": 3},
        required_level=12,
        base_experience=80,
        required_forge_level=2,
        crafting_duration=60
    ),
    "Orcish Steel Axe": Recipe(
        name="Orcish Steel Axe",
        weapon_type="Axe",
        material="Orcish Steel",
        base_value=100,
        required_materials={"Orcish Steel": 4, "Hardwood": 3, "Coal": 4},
        required_level=13,
        base_experience=85,
        required_forge_level=2,
        crafting_duration=60
    ),
    "Orcish Steel Warhammer": Recipe(
        name="Orcish Steel Warhammer",
        weapon_type="Warhammer",
        material="Orcish Steel",
        base_value=130,
        required_materials={"Orcish Steel": 6, "Hardwood": 3, "Coal": 5},
        required_level=14,
        base_experience=90,
        required_forge_level=2,
        crafting_duration=120
    ),
    "Silver Dagger": Recipe(
        name="Silver Dagger",
        weapon_type="Dagger",
        material="Silver",
        base_value=85,
        required_materials={"Silver": 2, "Leather": 2, "Coal": 3},
        required_level=15,
        base_experience=95,
        required_forge_level=3,
        crafting_duration=30
    ),
    "Silver Sword": Recipe(
        name="Silver Sword",
        weapon_type="Sword",
        material="Silver",
        base_value=150,
        required_materials={"Silver": 4, "Hardwood": 2, "Leather": 2, "Coal": 4},
        required_level=16,
        base_experience=105,
        required_forge_level=3,
        crafting_duration=65
    ),
    "Tempered Steel Sword": Recipe(
        name="Tempered Steel Sword",
        weapon_type="Sword",
        material="Tempered Steel",
        base_value=170,
        required_materials={"Tempered Steel": 5, "Hardwood": 3, "Leather": 2, "Coal": 5},
        required_level=17,
        base_experience=115,
        required_forge_level=3,
        crafting_duration=60
    ),
    "Tempered Steel Greatsword": Recipe(
        name="Tempered Steel Greatsword",
        weapon_type="Greatsword",
        material="Tempered Steel",
        base_value=260,
        required_materials={"Tempered Steel": 8, "Hardwood": 4, "Leather": 3, "Coal": 6},
        required_level=18,
        base_experience=130,
        required_forge_level=3,
        crafting_duration=120
    )
}