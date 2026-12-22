# main.py — бій героя з босом (Dungeon Code, версія 0.4)

from heroes import Warrior, Mage, Rogue
from enemies import Boss
from items import Weapon, Potion, Shield

CLASSES = {"1": Warrior, "2": Mage, "3": Rogue}

choice = input("Обери героя: 1 — Воїн, 2 — Маг, 3 — Розвідник: ")
name = input("Ім'я героя: ")
hero = CLASSES.get(choice, Mage)(name)

# Создаём предметы
sword = Weapon("Меч новачка", 4)
shield = Shield("Дерев'яний щит", 5)
small_potion = Potion("Мале зілля", 30)
big_potion = Potion("Велике зілля", 50)

# Добавляем предметы в инвентарь
hero.inventory.add(sword)
hero.inventory.add(shield)
hero.inventory.add(small_potion)
hero.inventory.add(big_potion)

# Экипируем оружие и щит
sword.equip(hero)
shield.equip(hero)

boss = Boss("Король гоблінів", 170, 11)

print("\n=== ГЕРОЙ ===")
print(hero)

print("\n=== БОС ===")
print(boss)

# Инвентарь до боя
print("\n=== ІНВЕНТАР ДО БОЮ ===")
print("Количество предметов:", len(hero.inventory))

for item in hero.inventory.items:
    print(item)

print("\n=== БІЙ ===")

round_no = 1

while hero.is_alive() and boss.is_alive():
    print(f"\n--- Раунд {round_no} ---")

    if round_no % 3 == 0:
        damage = hero.special(boss)
        print(
            f"{hero.name} — особливий удар! "
            f"-{damage} (у боса {boss.hp} HP)"
        )
    else:
        damage = hero.hit(boss)
        print(
            f"{hero.name} б'є {boss.name}: "
            f"-{damage} (у боса {boss.hp} HP)"
        )

    if boss.is_alive():
        damage = boss.hit(hero)
        print(
            f"{boss.name} б'є {hero.name}: "
            f"-{damage} (у героя {hero.hp} HP)"
        )

    # Автоматическое использование зелий
    if hero.is_alive() and hero.hp < hero.max_hp * 0.4:
        potion = hero.inventory.use_potion(hero)

        if potion:
            print(
                f"{hero.name} п'є «{potion.name}»: "
                f"HP {hero.hp}/{hero.max_hp}"
            )

    round_no += 1

print("\nПеремога!" if hero.is_alive() else "\nПоразка...")

# Инвентарь после боя
print("\n=== ІНВЕНТАР ПІСЛЯ БОЮ ===")
print("Количество предметов:", len(hero.inventory))

for item in hero.inventory.items:
    print(item)