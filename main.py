from weapon import Weapon

def main():
    sword = Weapon("Iron Sword", "Sword", "Iron", 30)
    dagger = Weapon("Iron Dagger", "Dagger", "Iron", 15)
    axe = Weapon("Iron Axe", "Axe", "Iron", 35)

    print(sword)
    print(dagger)
    print(axe)

if __name__ == "__main__":
    main()