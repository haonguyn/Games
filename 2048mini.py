import tkinter as tk
import random

GRID_LEN = 4
TILE_COLORS = {
    0: "#cdc1b4", 2: "#eee4da", 4: "#ede0c8", 8: "#f2b179",
    16: "#f59563", 32: "#f67c5f", 64: "#f65e3b",
    128: "#edcf72", 256: "#edcc61", 512: "#edc850",
    1024: "#edc53f", 2048: "#edc22e"
}

class Game2048:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("2048 Game 🧩")
        self.root.resizable(False, False)

        self.grid = [[0]*GRID_LEN for _ in range(GRID_LEN)]
        self.score = 0

        self.canvas = tk.Canvas(self.root, width=400, height=450, bg="#bbada0")
        self.canvas.pack()

        self.root.bind("<Key>", self.key_handler)

        self.draw_header()
        self.draw_tiles()
        self.spawn_tile()
        self.spawn_tile()

        self.update_ui()
        self.root.mainloop()

    def draw_header(self):
        self.canvas.create_rectangle(0, 0, 400, 50, fill="#bbada0", outline="#bbada0")
        self.score_text = self.canvas.create_text(200, 25, text="Score: 0", font=("Arial", 20), fill="white")

    def draw_tiles(self):
        self.tiles = []
        for i in range(GRID_LEN):
            row = []
            for j in range(GRID_LEN):
                x0 = j * 100
                y0 = i * 100 + 50
                tile = self.canvas.create_rectangle(x0+5, y0+5, x0+95, y0+95, fill="#cdc1b4", outline="#bbada0")
                text = self.canvas.create_text(x0+50, y0+50, text="", font=("Arial", 24, "bold"))
                row.append((tile, text))
            self.tiles.append(row)

    def update_ui(self):
        for i in range(GRID_LEN):
            for j in range(GRID_LEN):
                value = self.grid[i][j]
                rect, text = self.tiles[i][j]
                color = TILE_COLORS.get(value, "#3c3a32")
                self.canvas.itemconfig(rect, fill=color)
                self.canvas.itemconfig(text, text=str(value) if value != 0 else "")
        self.canvas.itemconfig(self.score_text, text=f"Score: {self.score}")

    def spawn_tile(self):
        empty = [(i, j) for i in range(GRID_LEN) for j in range(GRID_LEN) if self.grid[i][j] == 0]
        if empty:
            i, j = random.choice(empty)
            self.grid[i][j] = random.choice([2, 4])

    def compress(self, row):
        new_row = [x for x in row if x != 0]
        new_row += [0] * (GRID_LEN - len(new_row))
        return new_row

    def merge(self, row):
        for i in range(GRID_LEN - 1):
            if row[i] != 0 and row[i] == row[i + 1]:
                row[i] *= 2
                self.score += row[i]
                row[i + 1] = 0
        return row

    def move_left(self):
        moved = False
        new_grid = []
        for row in self.grid:
            compressed = self.compress(row)
            merged = self.merge(compressed)
            final = self.compress(merged)
            if row != final:
                moved = True
            new_grid.append(final)
        self.grid = new_grid
        return moved

    def move_right(self):
        self.grid = [row[::-1] for row in self.grid]
        moved = self.move_left()
        self.grid = [row[::-1] for row in self.grid]
        return moved

    def transpose(self):
        self.grid = [list(row) for row in zip(*self.grid)]

    def move_up(self):
        self.transpose()
        moved = self.move_left()
        self.transpose()
        return moved

    def move_down(self):
        self.transpose()
        moved = self.move_right()
        self.transpose()
        return moved

    def key_handler(self, event):
        key = event.keysym
        moved = False
        if key == 'Left':
            moved = self.move_left()
        elif key == 'Right':
            moved = self.move_right()
        elif key == 'Up':
            moved = self.move_up()
        elif key == 'Down':
            moved = self.move_down()

        if moved:
            self.spawn_tile()
            self.update_ui()
            if self.is_game_over():
                self.canvas.create_text(200, 250, text="Game Over 💀", font=("Arial", 32), fill="red")

    def is_game_over(self):
        for i in range(GRID_LEN):
            for j in range(GRID_LEN):
                if self.grid[i][j] == 0:
                    return False
                if j < GRID_LEN - 1 and self.grid[i][j] == self.grid[i][j + 1]:
                    return False
                if i < GRID_LEN - 1 and self.grid[i][j] == self.grid[i + 1][j]:
                    return False
        return True

# Chạy game
Game2048()
