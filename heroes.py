# heroes.py — клас Hero для гри Dungeon Code (версія 0.2)
import random
from items import Inventory
from characters import Character

CLASSES = {
    "Воїн": {"hp": (110, 140), "attack": (10, 16)},
    "Маг": {"hp": (70, 90), "attack": (16, 24)},
    "Розвідник": {"hp": (80, 100), "attack": (12, 20)},
    "Некромант": {"hp": (75, 95), "attack": (14, 22)},
}

class Hero(Character):
    title = "Герой"

    def __init__(self, name, max_hp, attack):
        super().__init__(name, max_hp, attack)
        self.inventory = Inventory()  # композиція: у героя є інвентар
    
    def special(self, target):
        """Особливий удар. Кожен клас перевизначає його по-своєму."""
        return self.hit(target)

    def __str__(self):
        return f"{self.title} {super().__str__()}"

class Warrior(Hero):
    title = "Воїн"

    def __init__(self, name):
        super().__init__(name, random.randint(110, 140), random.randint(10, 16))

    def special(self, target):
        """Удар щитом: шкода x1.5."""
        damage = int(self.attack * 1.5)
        target.take_damage(damage)
        return damage


class Mage(Hero):
    title = "Маг"

    def __init__(self, name):
        super().__init__(name, random.randint(70, 90), random.randint(16, 24))
        self.mana = 30

    def special(self, target):
        """Вогняна куля: шкода x2, витрачає 10 мани."""
        if self.mana < 10:
            print(f"  {self.name}: мало мани, звичайний удар")
            return self.hit(target)
        self.mana -= 10
        damage = self.attack * 2
        target.take_damage(damage)
        return damage


class Rogue(Hero):
    title = "Розвідник"

    def __init__(self, name):
        super().__init__(name, random.randint(80, 100), random.randint(12, 20))

    def special(self, target):
        """Підлий удар: x2, якщо ворог поранений (менше половини HP)."""
        damage = self.attack * 2 if target.hp < target.max_hp / 2 else self.attack
        target.take_damage(damage)
        return damage
   