from blacksmith import Blacksmith
from market import Market
from recipes import RECIPES

def display_menu(player):
    print(f"\n{' BLACKSMITH ':=^40}")
    print(f"Name: {player.name}")
    print(f"Gold: {player.gold}")
    print(f"Level: {player.level}")
    print("=" * 40)

    print("1. View Blacksmith")
    print("2. View Inventory")
    print("3. Visit Market")
    print("4. View Recipes")
    print("5. Forge Weapon")
    print("6. Sell Weapon")
    print("\n0. Exit Game")

    print("=" * 40)

def main():
    print(f"{' WELCOME TO BLACKSMITH ':=^40}")

    name = input("Enter your blacksmith's name: ").strip()

    if not name:
        name = "Apprentice"

    player = Blacksmith(name)
    market = Market()

    while True:
        display_menu(player)

        choice = input("Select an option: ").strip()

        if choice == "1":
            print(player)
        elif choice == "2":
            print(player.inventory)
        elif choice == "3":
            print(market)
        elif choice == "4":
            for recipe in RECIPES.values():
                print(recipe)
                print("-" * 40)
        elif choice == "5":
            print("Forging menu coming soon. ")
        elif choice == "6":
            print("Selling menu coming soon. ")
        elif choice == "0":
            print(f"\nUntil next time, {player.name}!")
            break
        else:
            print("Invalid option. Please try again.")

        input("\nPress Enter to continue")

if __name__ == "__main__":
    main()