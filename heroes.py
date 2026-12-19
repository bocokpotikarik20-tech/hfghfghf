from items import Inventory, Weapon, Potion


class Hero:
    def __init__(self, name: str, hp: int, base_damage: int):
        self.name = name
        self.max_hp = hp
        self.hp = hp
        self.base_damage = base_damage
        self.equipped_weapon: Weapon | None = None
        # Композиція: кожен герой створюється зі своїм інвентарем
        self.inventory = Inventory()

    def equip(self, weapon: Weapon):
        if weapon in self.inventory.items:
            self.equipped_weapon = weapon
            print(f"{self.name} екіпірував {weapon.name} (+{weapon.damage_bonus} до шкоди).")

    def get_total_damage(self) -> int:
        bonus = self.equipped_weapon.damage_bonus if self.equipped_weapon else 0
        return self.base_damage + bonus

    def drink_potion(self):
        potions = self.inventory.get_potions()
        if not potions:
            print(f"{self.name} шукає зілля, але в сумці порожньо!")
            return
        potion = potions[0]
        self.hp = min(self.max_hp, self.hp + potion.heal_amount)
        self.inventory.remove_item(potion)
        print(f"{self.name} випив {potion.name} і відновив HP до {self.hp}/{self.max_hp}.")

    def take_damage(self, amount: int):
        self.hp = max(0, self.hp - amount)
        print(f"  -> {self.name} отримує {amount} шкоди (залишилось {self.hp} HP).")

    def is_alive(self) -> bool:
        return self.hp > 0

    def special(self, target: "Hero"):
        """Базовий метод для перевизначення у підкласах."""
        raise NotImplementedError("Підклас має реалізувати special()")


class Warrior(Hero):
    def __init__(self, name: str):
        # Виклик конструктора батьківського класу Hero
        super().__init__(name=name, hp=150, base_damage=18)
        self.rage = 0

    def special(self, target: Hero):
        damage = int(self.get_total_damage() * 1.5)
        self.rage += 10
        print(f"[Воїн] {self.name} завдає нищівного удару мечем по {target.name}!")
        target.take_damage(damage)


class Mage(Hero):
    def __init__(self, name: str):
        super().__init__(name=name, hp=90, base_damage=10)
        self.mana = 100

    def special(self, target: Hero):
        if self.mana >= 30:
            self.mana -= 30
            damage = self.get_total_damage() * 2 + 15
            print(f"[Маг] {self.name} кидає Вогняну кулю в {target.name}! (Мана: {self.mana})")
            target.take_damage(damage)
        else:
            print(f"[Маг] У {self.name} замало мани! Звичайна атака посохом.")
            target.take_damage(self.get_total_damage())


class Rogue(Hero):
    def __init__(self, name: str):
        super().__init__(name=name, hp=110, base_damage=15)

    def special(self, target: Hero):
        # Подвійний швидкий удар
        hit = self.get_total_damage()
        print(f"[Розбійник] {self.name} робить стрімкий випад із тіні по {target.name}!")
        target.take_damage(hit)
        if target.is_alive():
            target.take_damage(hit)