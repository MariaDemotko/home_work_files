from ЛАБА_5 import show_menu
from colorama import init, Fore, Back, Style
init(autoreset=True)

"""
Базовый класс Character (Персонаж):
 Атрибуты: name (имя), health (здоровье, макс. 100), mana (мана, макс. 100),
level (уровень)
- Методы:
 - rest() — восстанавливает здоровье и ману (наследуется без изменений)
 - take_damage(damage) — получает урон
 - attack() — атакует (переопределяется в наследниках)
 - get_info() — возвращает информацию о персонаже (переопределяется)
"""
class Character:
    def __init__(self, name: str, health: int, mana: int, level: int):
        self.name = name
        self.health = max(0, min(health, 100))
        self.mana = max(0, min(mana, 100))
        self.level = level

    def rest(self):
        self.health = 100
        self.mana = 100
        print(f"{self.name} отдыхает... Здоровье и мана восстановлены!")

    def take_damage(self, damage):
        self.health -= damage
        if self.health < 0:
            self.health = 0
        print(f"{self.name} получил урон в {damage} единиц. HP: {self.health}")

    def attack(self):
        print(f"[{self.name}] Совершает стандартную атаку.")

    def get_info(self):
        return (f"[{self.name}]"
                f"Здоровье: [{self.health}] | "
                f"Мана: [{self.mana}] | "
                f"Уровень: [{self.level}]")


"""
Дочерний класс Warrior (Воин):
- Уникальные атрибуты: strength (сила), armor (броня)
- Переопределенный attack(): наносит физический урон, зависящий от силы
- Уникальный метод: shield_block() — блокирует урон щитом
"""
class Warrior(Character):
    def __init__(self, strength: int, armor: int, name, health, mana, level):
        super().__init__(name, health, mana, level)
        self.strength = strength
        self.armor = armor

    def attack(self):
        dmg = int(self.strength * 1.5 + 5)
        print(f"{self.name} наносит мощный удар мечом! Урон: {dmg} Сила: {self.strength}")

    def shield_block(self):
        print(f"{self.name} блокирует урон щитом!")

    def get_info(self):
        return (f"[{self.name}]"
                f"Здоровье: [{self.health}] | "
                f"Мана: [{self.mana}] | "
                f"Уровень: [{self.level}] | "
                f"Сила: [{self.strength}] | "
                f"Броня: [{self.armor}]")


"""
Дочерний класс Mage (Маг):
- Уникальные атрибуты: intelligence (интеллект), spell_list (список заклинаний)
- Переопределенный attack(): кастует огненный шар, тратя ману
- Уникальный метод: learn_spell(spell_name) — изучает новое заклинание
"""
class Mage(Character):
    def __init__(self, name, health, mana, level, intelligence, spell_list):
        super().__init__(name, health, mana, level)
        self.intelligence = intelligence
        # Гарантируем, что spell_list — это список
        if isinstance(spell_list, list):
            self.spell_list = spell_list
        else:
            # Если передали что-то другое (например, строку), делаем список из этого
            self.spell_list = [spell_list] if spell_list else []

    def learn_spell(self, spell_name: str):
        if not spell_name:
            return f"{self.name} не выучил ничего: пустое название."
        if spell_name not in self.spell_list:
            self.spell_list.append(spell_name)
            return f"{self.name} изучил новое заклинание: {spell_name}"
        return f"{self.name} уже знает заклинание: {spell_name}"

    def attack(self):
        if self.mana >= 20:
            self.mana -= 20
            dmg = int(self.intelligence * 2)
            print(f"{self.name} кастует Огненный шар! Урон: {dmg} (Мана: -20)")
        else:
            print(f"Недостаточно маны для атаки!")

    def get_info(self):
        return (f"[{self.name}]"
                f"Здоровье: [{self.health}] | "
                f"Мана: [{self.mana}] | "
                f"Уровень: [{self.level}] | "
                f"Интеллект: [{self.intelligence}] | "
                f"Заклинания: {self.spell_list}")


"""
Дочерний класс Archer (Лучник):
- Уникальные атрибуты: dexterity (ловкость), arrows_count (количество стрел)
- Переопределенный attack(): стреляет из лука, расходуя стрелы
- Уникальный метод: reload_arrows(count) — пополняет запас стрел
"""
class Archer(Character):
    def __init__(self, name, health, mana, level, dexterity, arrows_count):
        super().__init__(name, health, mana, level)
        self.dexterity = dexterity
        self.arrows_count = arrows_count

    def attack(self):
        if self.arrows_count > 0:
            self.arrows_count -= 1
            dmg = int(self.dexterity * 1.2)
            print(f"{self.name} стреляет из лука! Урон: {dmg} Стрел осталось: {self.arrows_count}")
        else:
            print(f"{self.name} не имеет стрел для выстрела.")

    def reload_arrows(self, count):
        self.arrows_count += count
        return f"{self.name} пополняет запас стрел: +{count}, стрел осталось: {self.arrows_count}"

    def get_info(self):
        return (f"[{self.name}]"
                f"Здоровье: [{self.health}] | "
                f"Мана: [{self.mana}] | "
                f"Уровень: [{self.level}] | "
                f"Ловкость: [{self.dexterity}] | "
                f"Стрелы: [{self.arrows_count}]")


def task4_demo():
    print(f"=============================================================================\n"
          f"           ДЕМО: ИГРОВЫЕ ПЕРСОНАЖИ\n"
          f"=============================================================================\n"
          f"         [Этап 1] Создание персонажей\n"
          f"-----------------------------------------------------------------------------")

    Arthur = Warrior(name="Артур", health=100, mana=50, strength=15, armor=10, level=1)
    Merlyn = Mage(name="Мерлин", health=70, mana=100, intelligence=20, spell_list=[], level=1)
    Legolas = Archer(name="Леголас", health=80, mana=60, dexterity=18, arrows_count=20, level=1)

    print(f"   Создан воин: Артур (HP: 100, Мана: 50, Уровень: 1)\n"
          f"   Создан маг: Мерлин (HP: 70, Мана: 100, Уровень: 1)\n"
          f"   Создан лучник: Леголас (HP: 80, Мана: 60, Уровень: 1)")

    print("-----------------------------------------------------------------------------\n"
          f"         [Этап 2] Вызов унаследованных методов (rest, take_damage)\n"
          f"-----------------------------------------------------------------------------")
    Arthur.rest()
    Merlyn.rest()
    Legolas.take_damage(20)

    print("-----------------------------------------------------------------------------\n"
          f"         [Этап  3] Вызов переопределенных методов (attack, get_info)\n"
          f"-----------------------------------------------------------------------------")

    Arthur.attack()
    print(Arthur.get_info())
    Merlyn.attack()
    print(Merlyn.get_info())
    Legolas.attack()
    print(Legolas.get_info())

    print(f"------------------------------------------------------------------------------\n"
          f"         [Этап 4] Демонстрация уникальных методов\n"
          f"------------------------------------------------------------------------------")
    Arthur.shield_block()
    print(Merlyn.learn_spell("Ледяная буря"))
    print(Legolas.reload_arrows(10))

    print(f" -----------------------------------------------------------------------------\n"
          f"         [Этап 5] Демонстрация изоляции состояний\n"
          f"------------------------------------------------------------------------------")

    Arthur.take_damage(30)
    print(Arthur.get_info())
    print(Merlyn.get_info())
    print(Legolas.get_info())

    print("Вывод: Урон применяется только к конкретному персонажу!")
    print("===============================================================================")
    print("Демонстрация завершена.")
    print("===============================================================================")
