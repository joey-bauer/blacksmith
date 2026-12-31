from blacksmith import Blacksmith
from market import Market
from recipes import RECIPES
from game_time import GameTime

def display_menu(player):
    print(f"\n{' BLACKSMITH ':=^40}")
    print(clock)
    print("=" * 40)

    print(f"Name: {player.name}")
    print(f"Gold: {player.gold}")
    print(f"Level: {player.level}")
    print(f"Experience: {player.experience}/{player.experience_to_next_level} XP")

    print("=" * 40)

    print("1. View Blacksmith")
    print("2. View Inventory")
    print("3. Visit Market")
    print("4. View Recipes")
    print("5. Forge Weapon")
    print("6. Sell Weapon")
    print("7. Upgrade Forge")
    print("8. Sleep until Tomorrow")
    print("\n0. Exit Game")

    print("=" * 40)

def visit_market(player, market):
    while True:
        print(f"\n{' MARKET ':=^40}")
        print(f"Available gold: {player.gold}\n")

        prices = market.material_prices
        materials = list(prices.keys())

        for index, material in enumerate(materials, start=1):
            price = prices[material]
            print(f"{index}. {material:<15}{price:>5} gold")

        print("\n0. Return to Main Menu")
        print("=" * 40)

        choice = input("Select a material: ").strip()

        if choice == "0":
            return

        try:
            index = int(choice) - 1

            if not 0 <= index < len(materials):
                print("Invalid material selection.")
                continue

            material = materials[index]

            quantity = int(input("Enter quantity: "))

            total_cost = prices[material] * quantity

            if market.buy_material(player, material, quantity):
                print(
                    f"\nSuccessfully purchased {quantity} "
                    f"{material} for {total_cost} gold."
                )
            else:
                print("\nYou do not have enough gold.")

        except ValueError as error:
            print(f"\nInvalid input: {error}")

        input("\nPress Enter to continue ")

def forge_weapon_menu(player):
    while True:
        print(f"\n{' FORGE ':^40}")
        print(f"Blacksmith Level: {player.level}\n")
        print(f"Forge Level: {player.forge.level}\n")

        recipes = list(RECIPES.values())

        for index, recipe in enumerate(recipes, start=1):
            if player.can_forge(recipe):
                status = "Craftable"
            else:
                status = "Unavailable"

            print(f"{index}. {recipe.name} [{status}]")
            print(f"  Required Level: {recipe.required_level}")
            print(f"  Required Level: {recipe.required_forge_level}")

            for material, quantity in recipe.required_materials.items():
                owned = player.inventory.get_material_quantity(material)
                print(f"  {material}: {owned}/{quantity}")

            print()

        print("0. Return to Main Menu")
        print("=" * 40)

        choice = input("Select a recipe: ").strip()

        if choice == "0":
            return

        try:
            index = int(choice) - 1

            if not 0 <= index < len(recipes):
                print("Invalid recipe selection.")
                continue

            recipe = recipes[index]
            previous_level = player.level
            weapon = player.forge_weapon(recipe)

            if weapon is not None:
                experience = player.calculate_experience(recipe, weapon)

                print(f"\nSuccessfully forged {weapon.name}!")
                print(f"Quality: {weapon.quality}")
                print(f"Value: {weapon.value} gold")
                print(f"Experience Gained: +{experience} XP")

                if player.level > previous_level:
                    print(f"\n{' LEVEL UP! ':=^40}")
                    print(f"Level: {previous_level} -> {player.level}")
                    print(f"Smithing Skill: {player.smithing_skill}")
                    print("=" * 40)

                    new_recipes = [
                        recipe for recipe in RECIPES.values()
                        if previous_level < recipe.required_level <= player.level
                    ]

                    if new_recipes:
                        print("\nNew Recipe Level Requirements Met:")

                        for new_recipe in new_recipes:
                            print(f" - {new_recipe.name}")

            else:
                print(f"\nYou do not meet the crafting requirements.")

        except ValueError:
            print("\nPlease enter a valid number.")

        input("\nPress Enter to continue ")

def sell_weapon_menu(player, market):
    while True:
        print(f"\n{' SELL WEAPONS ':=^40}")
        print(f"Available gold: {player.gold}\n")

        weapons = player.inventory.weapons

        if not weapons:
            print("You have no weapons to sell.")
            return

        for index, weapon in enumerate(weapons, start=1):
            print(f"{index}. {weapon}")

        total_value = sum(weapon.value for weapon in weapons) 

        print(f"\nA. Sell all weapons ({total_value} gold)")
        print("\n0. Return to Main Menu")
        print("=" * 40)

        choice = input("Select a weapon to sell: ").strip().lower()

        if choice == "0":
            return

        if choice == "a":
            confirmation = input(
                "Sell all weapons? (y/n): "
            ).strip().lower()

            if confirmation == "y":
                weapon_count = len(weapons)
                total_value = market.sell_all_weapons(player)

                print(
                    f"\nSuccessfully sold {weapon_count} weapons "
                    f"for {total_value} gold"
                )

            input("\nPress Enter to continue ")
            continue

        try:
            index = int(choice) - 1

            if not 0 <= index < len(weapons):
                print("Invalid weapon selection.")
                continue

            weapon = weapons[index]

            if market.sell_weapon(player, weapon):
                print(
                    f"\nSuccessfully sold {weapon.name} "
                    f"for {weapon.value} gold."
                )
            else:
                print("\nUnable to sell weapon.")

        except ValueError:
            print("\nPlease enter a valid number.")

        input("\nPress Enter to continue ")

def forge_upgrade_menu(player):
    while True:
        print("\n==== FORGE UPGRADES ====")
        print(player.forge)
        print(f"Available gold: {player.gold}")

        cost = player.forge.upgrade_cost

        if cost is None:
            print("\nYour forge is fully upgraded!")
            return

        print(f"\nNext upgrade cost: {cost} gold")

        print(f"\n1. Upgrade forge")
        print("0. Return to main menu")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            if player.upgrade_forge():
                print("\nForge successfully upgraded!")
                print(f"New forge: {player.forge.name}")
            else:
                print("\nYou do not have enough gold.")

        elif choice == "0":
            return

        else:
            print("\nInvalid selection.")

def main():
    print(f"{' WELCOME TO BLACKSMITH ':=^40}")

    name = input("Enter your blacksmith's name: ").strip()

    if not name:
        name = "Apprentice"

    player = Blacksmith(name)
    market = Market()
    clock = GameTime()

    while True:
        display_menu(player, clock)

        choice = input("Select an option: ").strip()

        if choice == "1":
            print(player)
        elif choice == "2":
            print(player.inventory)
        elif choice == "3":
            visit_market(player, market)
        elif choice == "4":
            for recipe in RECIPES.values():
                print(recipe)
                print("-" * 40)
        elif choice == "5":
            forge_weapon_menu(player)
        elif choice == "6":
            sell_weapon_menu(player, market)
        elif choice == "7":
            forge_upgrade_menu(player)
        elif choice == "8":
            confirmation = input("\nSleep until tomorrow? (y/n): ").strip().lower()
            if confirmation in ["yes", "y"]:
                clock.next_day()
                print("\nA new day begins!")
                print(clock)
            else:
                print(f"{player.name} decides to continue their day.")
        elif choice == "0":
            print(f"\nUntil next time, {player.name}!")
            break
        else:
            print("Invalid option. Please try again.")

        input("\nPress Enter to continue")


if __name__ == "__main__":
    main()