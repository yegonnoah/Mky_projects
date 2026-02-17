import tkinter as tk
import numpy as np
import math

ROWS = 6
COLS = 7
WINDOW_LENGTH = 4

class Connect4:
    def __init__(self):
        self.board = np.zeros((ROWS, COLS))
        self.current_player = 1

    def drop_piece(self, row, col):
        self.board[row][col] = self.current_player

    def is_valid_location(self, col):
        return self.board[ROWS-1][col] == 0

    def get_next_open_row(self, col):
        for r in range(ROWS):
            if self.board[r][col] == 0:
                return r

    def winning_move(self):
        # Check all winning conditions
        for r in range(ROWS):
            for c in range(COLS - 3):
                if self.board[r][c] == self.current_player and self.board[r][c + 1] == self.current_player and \
                   self.board[r][c + 2] == self.current_player and self.board[r][c + 3] == self.current_player:
                    return True
        for r in range(ROWS - 3):
            for c in range(COLS):
                if self.board[r][c] == self.current_player and self.board[r + 1][c] == self.current_player and \
                   self.board[r + 2][c] == self.current_player and self.board[r + 3][c] == self.current_player:
                    return True
        for r in range(ROWS - 3):
            for c in range(COLS - 3):
                if self.board[r][c] == self.current_player and self.board[r + 1][c + 1] == self.current_player and \
                   self.board[r + 2][c + 2] == self.current_player and self.board[r + 3][c + 3] == self.current_player:
                    return True
        for r in range(3, ROWS):
            for c in range(COLS - 3):
                if self.board[r][c] == self.current_player and self.board[r - 1][c + 1] == self.current_player and \
                   self.board[r - 2][c + 2] == self.current_player and self.board[r - 3][c + 3] == self.current_player:
                    return True
        return False

    def minimax(self, depth, alpha, beta, maximizing_player):
        valid_locations = [c for c in range(COLS) if self.is_valid_location(c)]
        is_terminal = self.winning_move() or len(valid_locations) == 0
        if depth == 0 or is_terminal:
            if is_terminal:
                if self.winning_move():
                    return (None, 100000000000000)
                else:
                    return (None, 0)
            else:
                return (None, 0)  # Neutral position
        if maximizing_player:
            value = -math.inf
            column = np.random.choice(valid_locations)
            for col in valid_locations:
                row = self.get_next_open_row(col)
                self.drop_piece(row, col)
                self.current_player = 2
                new_score = self.minimax(depth - 1, alpha, beta, False)[1]
                self.current_player = 1
                self.board[row][col] = 0
                if new_score > value:
                    value = new_score
                    column = col
                alpha = max(alpha, value)
                if beta <= alpha:
                    break
            return column, value
        else:
            value = math.inf
            column = np.random.choice(valid_locations)
            for col in valid_locations:
                row = self.get_next_open_row(col)
                self.drop_piece(row, col)
                self.current_player = 1
                new_score = self.minimax(depth - 1, alpha, beta, True)[1]
                self.current_player = 2
                self.board[row][col] = 0
                if new_score < value:
                    value = new_score
                    column = col
                beta = min(beta, value)
                if beta <= alpha:
                    break
            return column, value

class Connect4Game:
    def __init__(self, master):
        self.master = master
        self.game = Connect4()
        self.buttons = []
        self.create_board()
        self.master.title("Connect 4")

    def create_board(self):
        for c in range(COLS):
            button = tk.Button(self.master, text="Drop", command=lambda col=c: self.player_move(col))
            button.grid(row=0, column=c)
            self.buttons.append(button)
        self.canvas = tk.Canvas(self.master, width=700, height=600)
        self.canvas.grid(row=1, columnspan=COLS)
        self.update_board()

    def player_move(self, col):
        if self.game.is_valid_location(col):
            row = self.game.get_next_open_row(col)
            self.game.drop_piece(row, col)
            if self.game.winning_move():
                self.end_game("Player wins!")
                return
            self.game.current_player = 2
            self.ai_move()

    def ai_move(self):
        col, _ = self.game.minimax(5, -math.inf, math.inf, True)
        if col is not None and self.game.is_valid_location(col):
            row = self.game.get_next_open_row(col)
            self.game.drop_piece(row, col)
            if self.game.winning_move():
                self.end_game("AI wins!")
                return
            self.game.current_player = 1
        self.update_board()

    def end_game(self, message):
        self.canvas.create_text(350, 300, text=message, font=("Arial", 24), fill="red")
        for button in self.buttons:
            button.config(state=tk.DISABLED)

    def update_board(self):
        self.canvas.delete("all")
        for r in range(ROWS):
            for c in range(COLS):
                if self.game.board[r][c] == 1:
                    self.canvas.create_oval(c * 100 + 10, (ROWS - r - 1) * 100 + 10, c * 100 + 90, (ROWS - r) * 100 - 10, fill="red")
                elif self.game.board[r][c] == 2:
                    self.canvas.create_oval(c * 100 + 10, (ROWS - r - 1) * 100 + 10, c * 100 + 90, (ROWS - r) * 100 - 10, fill="yellow")

if __name__ == "__main__":
    root = tk.Tk()
    game_gui = Connect4Game(root)
    root.mainloop()
