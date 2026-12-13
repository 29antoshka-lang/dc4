# main_random_enemy.py — випадковий ворог зі списку (для ДЗ та розширення)
import random

from heroes import Hero
from enemies import Enemy

ENEMY_DATA = [
    {"name": "Гоблін", "hp": 60, "attack": 9},
    {"name": "Скелет-лучник", "hp": 50, "attack": 12},
    {"name": "Кам'яний голем", "hp": 110, "attack": 7},
]

hero = Hero("Nova", "Маг")
enemy = Enemy(**random.choice(ENEMY_DATA))

print("Герой:", hero)
print("На шляху з'явився:", enemy)
