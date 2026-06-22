from abc import ABC, abstractmethod

class BaseCharacter(ABC):
    def __init__(self, base_hp: int):
        self.__base_hp = base_hp
    @property
    def base_hp(self):
        return self.__base_hp
    @abstractmethod
    def attack_enemy(self):
        pass
    def __add__(self, other):
        if isinstance(other, BaseCharacter):
            return self.base_hp + other.base_hp
        raise TypeError("Chỉ cộng được với đối tượng BaseCharacter")

class Warrior(BaseCharacter):
    def __init__(self, base_hp: int, strength: int):
        super().__init__(base_hp)
        self.strength = strength
    def attack_enemy(self):
        return self.strength * 2.5

class MagicalStance:
    def attack_enemy(self):
        return 150.0

class Spellblade(Warrior, MagicalStance):
    def __init__(self, base_hp: int, strength: int):
        Warrior.__init__(self, base_hp, strength)
    def attack_enemy(self):
        return Warrior.attack_enemy(self) + MagicalStance.attack_enemy(self)

class VolcanoZone:
    def activate_buff(self, character):
        print("[Volcano Zone Effect]: Sức nóng dung nham kích hoạt! Gia tăng +20% sát thương cho Warrior!")
        dmg = character.attack_enemy() * 1.2
        print(f"Sát thương sau buff: {dmg}")
def apply_battleground_effect(environment, character):
    environment.activate_buff(character)

def main():
    current_hero = None
    while True:
        print("*" * 60)
        print("\n═══ RPG GAME CORE MENU ═══")
        print("1. Khởi tạo Ma kiếm sĩ Spellblade")
        print("2. Ra lệnh tấn công")
        print("0. Thoát trò chơi")
        print("*" * 60)
        choice = input("Chọn chức năng (0-2): ")
        if choice == "1":
            hp = int(input("Nhập lượng máu cơ bản (HP): "))
            strength = int(input("Nhập chỉ số sức mạnh (Strength): "))
            current_hero = Spellblade(hp, strength)
            print("\n[Thành công]: Khởi tạo nhân vật Spellblade thành công!")
            print("HP của nhân vật:", current_hero.base_hp)   
            print("Strength của nhân vật:", current_hero.strength)
        elif choice == "2":
            if current_hero is None:
                print("[Lỗi]: Chưa khởi tạo nhân vật!")
            else:
                dmg = current_hero.attack_enemy()
                print(f"Spellblade vung kiếm ma thuật gây sát thương: {dmg} DMG")
                volcano = VolcanoZone()
                apply_battleground_effect(volcano, current_hero)
        elif choice == "0":
            print("Thoát chương trình!")
            break
        else:
            print("Lựa chọn không hợp lệ!")

if __name__ == "__main__":
    main()

