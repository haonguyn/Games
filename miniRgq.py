import tkinter as tk
import random

class MiniRPG:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Mini RPG 🗡️")
        self.root.geometry("300x400")
        self.root.resizable(False, False)

        self.player_hp = 100
        self.monster_hp = 100
        self.player_max = 100
        self.monster_max = 100
        self.log = ""

        self.create_ui()
        self.update_ui()

        self.root.mainloop()

    def create_ui(self):
        self.lbl_title = tk.Label(self.root, text="Chiến Trận!", font=('Arial', 16, 'bold'))
        self.lbl_title.pack(pady=10)

        self.lbl_player = tk.Label(self.root, text="", font=('Arial', 12))
        self.lbl_player.pack()

        self.lbl_monster = tk.Label(self.root, text="", font=('Arial', 12))
        self.lbl_monster.pack()

        self.btn_attack = tk.Button(self.root, text="⚔️ Tấn Công", command=self.attack)
        self.btn_attack.pack(pady=10)

        self.btn_heal = tk.Button(self.root, text="❤️ Hồi Máu", command=self.heal)
        self.btn_heal.pack(pady=5)

        self.text_log = tk.Text(self.root, height=8, width=35)
        self.text_log.pack(pady=10)
        self.text_log.configure(state='disabled')

        self.btn_restart = tk.Button(self.root, text="🔁 Chơi lại", command=self.restart_game)
        self.btn_restart.pack(pady=5)
        self.btn_restart.config(state='disabled')

    def update_ui(self):
        self.lbl_player.config(text=f"👤 Người chơi: {self.player_hp}/{self.player_max} HP")
        self.lbl_monster.config(text=f"👾 Quái vật: {self.monster_hp}/{self.monster_max} HP")

    def log_event(self, text):
        self.text_log.configure(state='normal')
        self.text_log.insert(tk.END, text + "\n")
        self.text_log.see(tk.END)
        self.text_log.configure(state='disabled')

    def attack(self):
        if self.player_hp <= 0 or self.monster_hp <= 0:
            return

        player_dmg = random.randint(10, 25)
        monster_dmg = random.randint(8, 20)

        self.monster_hp -= player_dmg
        self.log_event(f"Bạn gây {player_dmg} sát thương!")

        if self.monster_hp > 0:
            self.player_hp -= monster_dmg
            self.log_event(f"Quái vật đánh lại {monster_dmg} sát thương!")
        else:
            self.log_event("🎉 Bạn đã đánh bại quái vật!")

        if self.player_hp <= 0:
            self.log_event("💀 Bạn đã gục ngã!")
            self.btn_attack.config(state='disabled')
            self.btn_heal.config(state='disabled')
            self.btn_restart.config(state='normal')

        if self.monster_hp <= 0:
            self.btn_attack.config(state='disabled')
            self.btn_heal.config(state='disabled')
            self.btn_restart.config(state='normal')

        self.player_hp = max(0, self.player_hp)
        self.monster_hp = max(0, self.monster_hp)
        self.update_ui()

    def heal(self):
        if self.player_hp <= 0 or self.monster_hp <= 0:
            return

        heal_amt = random.randint(15, 30)
        self.player_hp = min(self.player_hp + heal_amt, self.player_max)
        self.log_event(f"🩹 Bạn hồi {heal_amt} HP!")

        monster_dmg = random.randint(5, 15)
        self.player_hp -= monster_dmg
        self.log_event(f"👾 Quái vật đánh trong lúc bạn hồi máu: {monster_dmg} sát thương!")

        if self.player_hp <= 0:
            self.log_event("💀 Bạn đã gục ngã!")
            self.btn_attack.config(state='disabled')
            self.btn_heal.config(state='disabled')
            self.btn_restart.config(state='normal')

        self.player_hp = max(0, self.player_hp)
        self.update_ui()

    def restart_game(self):
        self.player_hp = self.player_max
        self.monster_hp = self.monster_max
        self.update_ui()
        self.text_log.configure(state='normal')
        self.text_log.delete("1.0", tk.END)
        self.text_log.configure(state='disabled')
        self.btn_attack.config(state='normal')
        self.btn_heal.config(state='normal')
        self.btn_restart.config(state='disabled')
        self.log_event("🔄 Trận đấu mới bắt đầu!")

# Chạy game
MiniRPG()
