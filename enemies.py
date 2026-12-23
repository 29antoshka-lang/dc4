# enemies.py — клас Enemy для гри Dungeon Code
from characters import Character

class Enemy(Character):
    pass

class Boss(Enemy):
    """Бос: коли HP менше половини, впадає в лють і б'є сильніше."""

    def hit(self, target):
        damage = self.attack
        if self.hp < self.max_hp / 2:
            damage = int(self.attack * 1.5)
            print(f"  {self.name} у люті!")

        damage = target.take_damage(damage)
        return damage