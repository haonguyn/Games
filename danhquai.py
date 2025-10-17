import tkinter as tk
import random

class CombatAnimationGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Combat Có Chuyển Động!")

        # Canvas để vẽ nhân vật
        self.canvas = tk.Canvas(root, width=400, height=200, bg="white")
        self.canvas.pack()

        # Tạo 2 nhân vật bằng hình tròn
        self.player = self.canvas.create_oval(50, 80, 100, 130, fill="blue")     # người chơi
        self.monster = self.canvas.create_oval(300, 80, 350, 130, fill="red")    # quái vật

        self.player_hp = 100
        self.monster_hp = 100
        self.turn = 1

        self.attack_btn = tk.Button(root, text="⚔️ Tấn công", font=("Arial", 14), command=self.attack)
        self.attack_btn.pack(pady=10)

        self.log = tk.Text(root, height=10, width=50)
        self.log.pack()
        self.write_log("Trận chiến bắt đầu!\n")

    def write_log(self, text):
        self.log.insert(tk.END, text + "\n")
        self.log.see(tk.END)

    def attack(self):
        if self.player_hp <= 0 or self.monster_hp <= 0:
            return

        self.write_log(f"\n🔄 Lượt {self.turn}")
        self.animate_attack(self.player, direction=+10, callback=self.player_attack)

    def player_attack(self):
        dmg = random.randint(10, 30)
        self.monster_hp -= dmg
        self.write_log(f"👊 Người chơi gây {dmg} sát thương! Quái vật còn {max(self.monster_hp, 0)} HP.")
        self.update_health()

        if self.monster_hp <= 0:
            self.write_log("🎉 Người chơi chiến thắng!")
            self.attack_btn.config(state="disabled")
        else:
            self.root.after(500, lambda: self.animate_attack(self.monster, direction=-10, callback=self.monster_attack))

    def monster_attack(self):
        dmg = random.randint(10, 30)
        self.player_hp -= dmg
        self.write_log(f"💥 Quái vật phản đòn gây {dmg} sát thương! Người chơi còn {max(self.player_hp, 0)} HP.")
        self.update_health()

        if self.player_hp <= 0:
            self.write_log("💀 Bạn đã bị hạ gục!")
            self.attack_btn.config(state="disabled")

        self.turn += 1

    def animate_attack(self, obj, direction, callback, step=0):
        if step < 5:
            self.canvas.move(obj, direction, 0)
            self.root.after(50, lambda: self.animate_attack(obj, direction, callback, step+1))
        elif step < 10:
            self.canvas.move(obj, -direction, 0)
            self.root.after(50, lambda: self.animate_attack(obj, direction, callback, step+1))
        else:
            callback()

    def update_health(self):
        self.canvas.itemconfig(self.player, fill="blue" if self.player_hp > 0 else "gray")
        self.canvas.itemconfig(self.monster, fill="red" if self.monster_hp > 0 else "gray")

if __name__ == "__main__":
    root = tk.Tk()
    game = CombatAnimationGame(root)
    root.mainloop()
