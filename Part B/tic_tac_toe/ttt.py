import tkinter as tk
from tkinter import messagebox

# Constants
PLAYER_X = 'X'
PLAYER_O = 'O'
EMPTY = ' '

class TicTacToe:
    def __init__(self):
        self.board = [[EMPTY] * 3 for _ in range(3)]
        self.current_player = PLAYER_X

    def reset(self):
        self.board = [[EMPTY] * 3 for _ in range(3)]
        self.current_player = PLAYER_X

    def is_winner(self, player):
        for row in self.board:
            if all(cell == player for cell in row):
                return True
        for col in range(3):
            if all(self.board[row][col] == player for row in range(3)):
                return True
        if all(self.board[i][i] == player for i in range(3)) or all(self.board[i][2 - i] == player for i in range(3)):
            return True
        return False

    def is_draw(self):
        return all(cell != EMPTY for row in self.board for cell in row)

    def minimax(self, depth, is_maximizing):
        if self.is_winner(PLAYER_O):
            return 1
        if self.is_winner(PLAYER_X):
            return -1
        if self.is_draw():
            return 0

        if is_maximizing:
            best_score = float('-inf')
            for i in range(3):
                for j in range(3):
                    if self.board[i][j] == EMPTY:
                        self.board[i][j] = PLAYER_O
                        score = self.minimax(depth + 1, False)
                        self.board[i][j] = EMPTY
                        best_score = max(score, best_score)
            return best_score
        else:
            best_score = float('inf')
            for i in range(3):
                for j in range(3):
                    if self.board[i][j] == EMPTY:
                        self.board[i][j] = PLAYER_X
                        score = self.minimax(depth + 1, True)
                        self.board[i][j] = EMPTY
                        best_score = min(score, best_score)
            return best_score

    def best_move(self):
        best_score = float('-inf')
        move = (-1, -1)
        for i in range(3):
            for j in range(3):
                if self.board[i][j] == EMPTY:
                    self.board[i][j] = PLAYER_O
                    score = self.minimax(0, False)
                    self.board[i][j] = EMPTY
                    if score > best_score:
                        best_score = score
                        move = (i, j)
        return move

class TicTacToeGUI(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Tic Tac Toe")
        self.tic_tac_toe = TicTacToe()
        self.buttons = [[None] * 3 for _ in range(3)]
        self.create_widgets()
        self.update_board()

    def create_widgets(self):
        for i in range(3):
            for j in range(3):
                button = tk.Button(self, text=EMPTY, font=('Arial', 40), width=5, height=2,
                                   command=lambda x=i, y=j: self.player_move(x, y))
                button.grid(row=i, column=j)
                self.buttons[i][j] = button

    def player_move(self, row, col):
        if self.tic_tac_toe.board[row][col] == EMPTY:
            self.tic_tac_toe.board[row][col] = PLAYER_X
            if self.tic_tac_toe.is_winner(PLAYER_X):
                self.update_board()
                messagebox.showinfo("Game Over", "Player X wins!")
                self.reset_game()
            elif self.tic_tac_toe.is_draw():
                self.update_board()
                messagebox.showinfo("Game Over", "It's a draw!")
                self.reset_game()
            else:
                self.ai_move()

    def ai_move(self):
        row, col = self.tic_tac_toe.best_move()
        self.tic_tac_toe.board[row][col] = PLAYER_O
        if self.tic_tac_toe.is_winner(PLAYER_O):
            self.update_board()
            messagebox.showinfo("Game Over", "Player O wins!")
            self.reset_game()
        elif self.tic_tac_toe.is_draw():
            self.update_board()
            messagebox.showinfo("Game Over", "It's a draw!")
            self.reset_game()
        else:
            self.update_board()

    def update_board(self):
        for i in range(3):
            for j in range(3):
                self.buttons[i][j].config(text=self.tic_tac_toe.board[i][j])

    def reset_game(self):
        self.tic_tac_toe.reset()
        self.update_board()

if __name__ == "__main__":
    app = TicTacToeGUI()
    app.mainloop()
