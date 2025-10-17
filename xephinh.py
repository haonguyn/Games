import tkinter as tk
import random

# Cấu hình game
CELL_SIZE = 30
COLUMNS = 10
ROWS = 20
DELAY = 500  # ms

# Các khối Tetris
SHAPES = {
    'I': [[1, 1, 1, 1]],
    'O': [[1, 1], [1, 1]],
    'T': [[0, 1, 0], [1, 1, 1]],
    'S': [[0, 1, 1], [1, 1, 0]],
    'Z': [[1, 1, 0], [0, 1, 1]],
    'J': [[1, 0, 0], [1, 1, 1]],
    'L': [[0, 0, 1], [1, 1, 1]]
}

COLORS = {
    'I': 'cyan', 'O': 'yellow', 'T': 'purple',
    'S': 'green', 'Z': 'red', 'J': 'blue', 'L': 'orange'
}

class Tetris:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Tetris 🧱")
        self.canvas = tk.Canvas(self.root, width=COLUMNS*CELL_SIZE, height=ROWS*CELL_SIZE, bg="black")
        self.canvas.pack()

        self.board = [[None for _ in range(COLUMNS)] for _ in range(ROWS)]

        self.score = 0
        self.game_over = False

        self.root.bind("<Key>", self.key_pressed)

        self.spawn_new_piece()
        self.update()

        self.root.mainloop()

    def spawn_new_piece(self):
        self.shape_type = random.choice(list(SHAPES.keys()))
        self.shape = SHAPES[self.shape_type]
        self.color = COLORS[self.shape_type]
        self.x = COLUMNS // 2 - len(self.shape[0]) // 2
        self.y = 0

        if self.check_collision(self.shape, self.x, self.y):
            self.game_over = True

    def draw_board(self):
        self.canvas.delete("all")
        for y in range(ROWS):
            for x in range(COLUMNS):
                color = self.board[y][x]
                if color:
                    self.draw_cell(x, y, color)

        # Vẽ khối hiện tại
        for dy, row in enumerate(self.shape):
            for dx, cell in enumerate(row):
                if cell:
                    self.draw_cell(self.x + dx, self.y + dy, self.color)

    def draw_cell(self, x, y, color):
        x1 = x * CELL_SIZE
        y1 = y * CELL_SIZE
        x2 = x1 + CELL_SIZE
        y2 = y1 + CELL_SIZE
        self.canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="gray")

    def check_collision(self, shape, x, y):
        for dy, row in enumerate(shape):
            for dx, cell in enumerate(row):
                if cell:
                    nx, ny = x + dx, y + dy
                    if nx < 0 or nx >= COLUMNS or ny >= ROWS:
                        return True
                    if ny >= 0 and self.board[ny][nx]:
                        return True
        return False

    def lock_piece(self):
        for dy, row in enumerate(self.shape):
            for dx, cell in enumerate(row):
                if cell:
                    self.board[self.y + dy][self.x + dx] = self.color
        self.clear_lines()
        self.spawn_new_piece()

    def clear_lines(self):
        new_board = []
        lines_cleared = 0
        for row in self.board:
            if all(row):
                lines_cleared += 1
            else:
                new_board.append(row)
        for _ in range(lines_cleared):
            new_board.insert(0, [None] * COLUMNS)
        self.board = new_board
        self.score += lines_cleared * 100

    def rotate(self):
        new_shape = list(zip(*self.shape[::-1]))
        if not self.check_collision(new_shape, self.x, self.y):
            self.shape = new_shape

    def move(self, dx):
        if not self.check_collision(self.shape, self.x + dx, self.y):
            self.x += dx

    def drop(self):
        if not self.check_collision(self.shape, self.x, self.y + 1):
            self.y += 1
        else:
            self.lock_piece()

    def key_pressed(self, event):
        if self.game_over:
            return
        if event.keysym == 'Left':
            self.move(-1)
        elif event.keysym == 'Right':
            self.move(1)
        elif event.keysym == 'Down':
            self.drop()
        elif event.keysym == 'Up':
            self.rotate()

        self.draw_board()

    def update(self):
        if not self.game_over:
            self.drop()
            self.draw_board()
            self.root.after(DELAY, self.update)
        else:
            self.canvas.create_text(COLUMNS*CELL_SIZE//2, ROWS*CELL_SIZE//2,
                                    text="GAME OVER", fill="white", font=("Arial", 24))

# Chạy game
Tetris()
