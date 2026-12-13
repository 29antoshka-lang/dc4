# heroes.py — клас Hero для гри Dungeon Code (версія 0.2)
import random

CLASSES = {
    "Воїн": {"hp": (110, 140), "attack": (10, 16)},
    "Маг": {"hp": (70, 90), "attack": (16, 24)},
    "Розвідник": {"hp": (80, 100), "attack": (12, 20)},
    "Некромант": {"hp": (75, 95), "attack": (14, 22)},
}


class Hero:
    game = "Dungeon Code"  # атрибут класу: спільний для всіх героїв
    count = 0              # скільки героїв уже створено

    def __init__(self, name, hero_class):
        stats = CLASSES[hero_class]
        self.name = name
        self.hero_class = hero_class
        self.max_hp = random.randint(*stats["hp"])
        self._hp = self.max_hp
        self.attack = random.randint(*stats["attack"])
        Hero.count += 1

    @property
    def hp(self):
        return self._hp

    @hp.setter
    def hp(self, value):
        # HP не може бути меншим за 0 і більшим за максимум
        self._hp = max(0, min(value, self.max_hp))

    def is_alive(self):
        return self._hp > 0

    def take_damage(self, amount):
        self.hp -= amount

    def hit(self, target):
        target.take_damage(self.attack)
        return self.attack

    def __str__(self):
        return f"{self.name} ({self.hero_class}) HP {self.hp}/{self.max_hp} ATK {self.attack}"

    def __repr__(self):
        return f"Hero({self.name!r}, {self.hero_class!r})"
