class Hero:
    def __init__(self, name):
        self.name = name
        self._level = 1
        self._xp = 0
        self._hp = 100

    @property
    def level(self):
        return self._level

    @property
    def xp(self):
        return self._xp

    @property
    def max_hp(self):
        return 100 + 20 * (self._level - 1)

    @property
    def hp(self):
        return self._hp

    @property
    def is_alive(self):
        return self._hp > 0

    def gain_xp(self, points):
        if points <= 0:
            raise ValueError("Опыт должен быть положительным")
        if not self.is_alive:
            raise ValueError("Мёртвый герой не может получать опыт")

        self._xp += points
        leveled_up = False
        while self._xp >= 100 * self._level:
            self._xp -= 100 * self._level
            self._level += 1
            leveled_up = True

        if leveled_up:
            self._hp = self.max_hp

    def take_damage(self, amount):
        if amount <= 0:
            raise ValueError("Урон должен быть положительным")
        self._hp -= amount
        if self._hp < 0:
            self._hp = 0

    def heal(self, amount):
        if amount <= 0:
            raise ValueError("Лечение должно быть положительным")
        if not self.is_alive:
            raise ValueError("Мёртвых не лечат")
        self._hp += amount
        if self._hp > self.max_hp:
            self._hp = self.max_hp

    def attack(self, other):
        if not isinstance(other, Hero):
            raise TypeError("Атаковать можно только другого героя")
        if other is self:
            raise ValueError("Нельзя атаковать самого себя")
        if not self.is_alive or not other.is_alive:
            raise ValueError("Мёртвый герой не может атаковать или быть целью")

        damage = 10 * self._level
        other.take_damage(damage)
        if not other.is_alive:
            self.gain_xp(50 * other.level)

    def __repr__(self):
        return f"Hero('{self.name}', level={self._level}, xp={self._xp}, hp={self._hp}/{self.max_hp})"


if __name__ == '__main__':
    arthur = Hero("Артур")
    arthur.gain_xp(250)
    print(arthur)
    orc = Hero("Орк")
    orc.take_damage(85)
    print(orc.hp)
    arthur.attack(orc)
    print(orc.is_alive)
    print(arthur)