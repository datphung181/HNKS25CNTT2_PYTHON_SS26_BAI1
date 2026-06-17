# Lớp cha: Nhân vật cơ bản
class Character:
    def __init__(self, name, hp, attack_power):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power

# Lớp con: Chiến binh cận chiến
class Warrior(Character):
    def __init__(self, name, hp, attack_power, bonus_armor):
        # Sửa lỗi 1: Gọi hàm khởi tạo của lớp cha để kế thừa thuộc tính
        super().__init__(name, hp, attack_power)
        self.bonus_armor = bonus_armor

    def get_total_power(self):
        """Tính tổng sức mạnh chiến đấu"""
        return self.attack_power + self.bonus_armor

    def __gt__(self, other):
        """Nạp chồng toán tử > để so sánh 2 chiến binh (Sửa lỗi 2)"""
        return self.get_total_power() > other.get_total_power()


def handle_create_warriors():
    """Khởi tạo các chiến binh cho trận đấu"""
    # Arthur: 150 + 50 = 200
    w1 = Warrior("Arthur", 1000, 150, 50)
    # Lancelot: 180 + 10 = 190
    w2 = Warrior("Lancelot", 900, 180, 10)
    return w1, w2

def handle_matchmaking(w1, w2):
    """Thực hiện so sánh sức mạnh và ghép trận"""
    print(f"Chiến binh {w1.name} xuất trận")
    print(f"Chiến binh {w2.name} xuất trận")
    
    # Sử dụng toán tử > nhờ đã định nghĩa __gt__
    if w1 > w2:
        print(f"{w1.name} mạnh hơn {w2.name}")
    elif w2 > w1:
        print(f"{w2.name} mạnh hơn {w1.name}")
    else:
        print("Hai chiến binh có sức mạnh ngang nhau")


def main():
    w1 = None
    w2 = None
    
    while True:
        print("\n=== RIKKEI STUDIOS - BATTLE SYSTEM ===")
        print("1 Khởi tạo chiến binh")
        print("2 So sánh sức mạnh Matchmaking")
        print("3 Thoát")
        
        choice = input("Chọn chức năng (1-3): ")
        
        if choice == '1':
            w1, w2 = handle_create_warriors()
            print("Khởi tạo các chiến binh thành công")
        elif choice == '2':
            if w1 and w2:
                handle_matchmaking(w1, w2)
            else:
                print("Vui lòng khởi tạo chiến binh ở chức năng 1 trước")
        elif choice == '3':
            print("Kết thúc chương trình")
            break
        else:
            print("Lựa chọn không hợp lệ")

if __name__ == "__main__":
    main()