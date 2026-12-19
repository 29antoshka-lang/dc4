# main.py — бій героя з босом (Dungeon Code, версія 0.3)
from heroes import Warrior, Mage, Rogue
from enemies import Boss
from items import Weapon, Potion

CLASSES = {"1": Warrior, "2": Mage, "3": Rogue}

choice = input("Обери героя: 1 — Воїн, 2 — Маг, 3 — Розвідник: ")
name = input("Ім'я героя: ")
hero = CLASSES.get(choice, Mage)(name)

sword = Weapon("Меч новачка", 4)
hero.inventory.add(sword)
hero.inventory.add(Potion("Мале зілля", 30))
sword.equip(hero)

boss = Boss("Король гоблінів", 170, 11)
print(hero)
print(boss)

round_no = 1
while hero.is_alive() and boss.is_alive():
    print(f"\n--- Раунд {round_no} ---")
    if round_no % 3 == 0:
        damage = hero.special(boss)
        print(f"{hero.name} — особливий удар! -{damage}  (у боса {boss.hp} HP)")
    else:
        damage = hero.hit(boss)
        print(f"{hero.name} б'є {boss.name}: -{damage}  (у боса {boss.hp} HP)")

    if boss.is_alive():
        damage = boss.hit(hero)
        print(f"{boss.name} б'є {hero.name}: -{damage}  (у героя {hero.hp} HP)")

    if hero.is_alive() and hero.hp < hero.max_hp * 0.4:
        potion = hero.inventory.use_potion(hero)
        if potion:
            print(f"{hero.name} п'є «{potion.name}»: HP {hero.hp}")

    round_no += 1

print("\nПеремога!" if hero.is_alive() else "\nПоразка...")
