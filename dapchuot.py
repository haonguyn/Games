import tkinter as tk
import random

class WhackAMole:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("🐭 Đập Chuột!")
        self.score = 0
        self.time_left = 30  # thời gian chơi (giây)
        self.buttons = []

        self.label_score = tk.Label(self.root, text="Điểm: 0", font=("Arial", 14))
        self.label_score.pack()

        self.label_timer = tk.Label(self.root, text="Thời gian: 30", font=("Arial", 12))
        self.label_timer.pack()

        self.frame = tk.Frame(self.root)
        self.frame.pack()

        # Tạo lưới nút 3x3
        for i in range(3):
            row = []
            for j in range(3):
                btn = tk.Button(self.frame, width=10, height=4, command=lambda x=i, y=j: self.hit(x, y))
                btn.grid(row=i, column=j, padx=5, pady=5)
                row.append(btn)
            self.buttons.append(row)

        self.mole_pos = (0, 0)
        self.spawn_mole()
        self.update_timer()

        self.root.mainloop()

    def spawn_mole(self):
        # Xóa mole cũ
        for row in self.buttons:
            for btn in row:
                btn.config(text="", bg="SystemButtonFace")

        # Tạo mole mới
        x = random.randint(0, 2)
        y = random.randint(0, 2)
        self.mole_pos = (x, y)
        self.buttons[x][y].config(text="🐭", bg="lightgreen")

        if self.time_left > 0:
            self.root.after(800, self.spawn_mole)

    def hit(self, x, y):
        if (x, y) == self.mole_pos:
            self.score += 1
            self.label_score.config(text=f"Điểm: {self.score}")
            self.buttons[x][y].config(text="", bg="yellow")
            self.mole_pos = (-1, -1)  # ngăn spam

    def update_timer(self):
        if self.time_left > 0:
            self.time_left -= 1
            self.label_timer.config(text=f"Thời gian: {self.time_left}")
            self.root.after(1000, self.update_timer)
        else:
            self.label_timer.config(text="⏰ Hết giờ!")
            self.end_game()

    def end_game(self):
        for row in self.buttons:
            for btn in row:
                btn.config(state='disabled')
        self.label_score.config(text=f"🎉 Điểm cuối: {self.score}")

# Chạy game
WhackAMole()
