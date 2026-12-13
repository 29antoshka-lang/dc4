# main.py — арена с тремя врагами
from heroes import Hero
from enemies import Enemy
from main_random_enemy import ENEMY_DATA

hero = Hero("Nova", "Маг")

print("Герой:", hero)
print("\n=== АРЕНА ===")

defeated = 0

for data in ENEMY_DATA:
    enemy = Enemy(**data)

    print("\nНа арену выходит:", enemy)

    round_no = 1

    while hero.is_alive() and enemy.is_alive():
        print(f"\n--- Раунд {round_no} ---")

        damage = hero.hit(enemy)
        print(f"{hero.name} б'є {enemy.name}: -{damage} HP")

        if enemy.is_alive():
            damage = enemy.hit(hero)
            print(f"{enemy.name} б'є {hero.name}: -{damage} HP")

        round_no += 1

    if hero.is_alive():
        print(f"{enemy.name} переможений!")
        defeated += 1
    else:
        print("Поразка! Герой загинув.")
        break

print(f"\nПереможено ворогів: {defeated} з {len(ENEMY_DATA)}")