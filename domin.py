import random

def in_ban_choi(da_chon):
    print("\nBảng chơi:")
    for i in range(1, 10):
        if i in da_chon:
            print(" ", da_chon[i], end=" ")
        else:
            print(" ", i, end=" ")
        if i % 3 == 0:
            print()

def choi_game():
    o_minh = random.randint(1, 9)
    da_chon = {}
    so_luot = 0
    print("🎮 Chào mừng đến với game Dò Mìn (3x3)!")
    print("Chọn một ô (1 đến 9). Đừng chọn trúng mìn 💣!")

    while so_luot < 8:
        in_ban_choi(da_chon)

        try:
            chon = int(input("👉 Nhập số ô bạn muốn mở (1-9): "))
        except ValueError:
            print("⚠️ Nhập số thôi bạn ơi!")
            continue

        if chon < 1 or chon > 9:
            print("⚠️ Số không hợp lệ! Chọn từ 1 đến 9.")
            continue
        if chon in da_chon:
            print("⚠️ Ô này bạn đã chọn rồi!")
            continue

        if chon == o_minh:
            print("💥 Bạn đã đụng trúng mìn! GAME OVER.")
            da_chon[chon] = "💣"
            in_ban_choi(da_chon)
            return
        else:
            da_chon[chon] = "✅"
            so_luot += 1

    print("🎉 Bạn đã mở hết mà không trúng mìn! YOU WIN!")
    da_chon[o_minh] = "💣"
    in_ban_choi(da_chon)

choi_game()
