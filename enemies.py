


class Enemy:
    """ The base class for all enemies in the game. """

    def __init__(self, name: str, description: str, hp: int, damage: int) -> None:
        self.name = name
        self.description = description
        self.hp = hp
        self.damage = damage

    def __str__(self) -> str:
        return "{}\n=====\n{}\nHP: {}\nDamage: {}\n".format(
            self.name, self.description, self.hp, self.damage
        )

    def is_alive(self) -> bool:
        return self.hp > 0

class GiantSpider(Enemy):
    def __init__(self, hp: int = 10, damage: int = 2) -> None:
        super().__init__(
            name="Giant Spider",
            description="A large hairy spider the size of a small dog.",
            hp=hp,
            damage=damage,
        )


class Ogre(Enemy):
    def __init__(self, hp: int = 30, damage: int = 15) -> None:
        super().__init__(
            name="Ogre",
            description="A large hideous man-like creature.",
            hp=hp,
            damage=damage,
        )

