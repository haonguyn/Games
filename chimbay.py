import tkinter as tk
import random

# Cấu hình chính
WINDOW_WIDTH = 400
WINDOW_HEIGHT = 600
GRAVITY = 2
JUMP_STRENGTH = -20
PIPE_SPEED = 5
PIPE_WIDTH = 60
PIPE_GAP = 150

class FlappyGame:
    def __init__(self, root):
        self.root = root
        self.root.title("🐤 Flappy Bird Clone")
        self.canvas = tk.Canvas(root, width=WINDOW_WIDTH, height=WINDOW_HEIGHT, bg="skyblue")
        self.canvas.pack()

        # Khởi tạo chim
        self.bird = self.canvas.create_oval(50, 250, 80, 280, fill="yellow")
        self.bird_velocity = 0

        # Danh sách ống
        self.pipes = []
        self.score = 0
        self.score_text = self.canvas.create_text(200, 30, text="0", font=("Arial", 24), fill="white")

        # Sự kiện
        self.root.bind("<space>", self.jump)

        # Bắt đầu game
        self.spawn_pipe()
        self.update()

    def jump(self, event):
        self.bird_velocity = JUMP_STRENGTH

    def spawn_pipe(self):
        gap_y = random.randint(100, 400)
        top = self.canvas.create_rectangle(WINDOW_WIDTH, 0, WINDOW_WIDTH + PIPE_WIDTH, gap_y, fill="green")
        bottom = self.canvas.create_rectangle(WINDOW_WIDTH, gap_y + PIPE_GAP,
                                              WINDOW_WIDTH + PIPE_WIDTH, WINDOW_HEIGHT, fill="green")
        self.pipes.append((top, bottom))

    def update(self):
        # Chim rơi
        self.bird_velocity += GRAVITY
        self.canvas.move(self.bird, 0, self.bird_velocity)

        # Di chuyển và kiểm tra va chạm ống
        for top, bottom in self.pipes:
            self.canvas.move(top, -PIPE_SPEED, 0)
            self.canvas.move(bottom, -PIPE_SPEED, 0)

            # Lấy tọa độ để check va chạm
            bird_coords = self.canvas.bbox(self.bird)
            top_coords = self.canvas.bbox(top)
            bottom_coords = self.canvas.bbox(bottom)

            if self.check_collision(bird_coords, top_coords) or self.check_collision(bird_coords, bottom_coords):
                self.game_over()
                return

        # Xóa ống ra ngoài và cộng điểm
        if self.pipes and self.canvas.coords(self.pipes[0][0])[2] < 0:
            for pipe in self.pipes.pop(0):
                self.canvas.delete(pipe)
            self.score += 1
            self.canvas.itemconfig(self.score_text, text=str(self.score))

        # Chim rơi khỏi màn hình
        if self.canvas.coords(self.bird)[3] > WINDOW_HEIGHT:
            self.game_over()
            return

        # Tạo ống mới định kỳ
        if len(self.pipes) == 0 or self.canvas.coords(self.pipes[-1][0])[0] < 200:
            self.spawn_pipe()

        self.root.after(30, self.update)

    def check_collision(self, bird, pipe):
        return not (
            bird[2] < pipe[0] or bird[0] > pipe[2] or
            bird[3] < pipe[1] or bird[1] > pipe[3]
        )

    def game_over(self):
        self.canvas.create_text(200, 300, text="💀 Game Over", font=("Arial", 32), fill="red")

# Chạy game
root = tk.Tk()
game = FlappyGame(root)
root.mainloop()
