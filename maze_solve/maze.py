import numpy as np
import heapq
import tkinter as tk
from tkinter import messagebox

class MazeSolver:
    def __init__(self, maze, start, goal):
        self.maze = maze
        self.start = start
        self.goal = goal
        self.rows, self.cols = maze.shape
        self.explored = []
        self.path = []
        self.cell_size = 40
        
        self.root = tk.Tk()
        self.canvas = tk.Canvas(self.root, width=self.cols * self.cell_size, height=self.rows * self.cell_size)
        self.canvas.pack()
        self.draw_maze()
        self.solve_maze()

    def manhattan_distance(self, point1, point2):
        return abs(point1[0] - point2[0]) + abs(point1[1] - point2[1])

    def greedy_best_first_search(self):
        open_list = []
        heapq.heappush(open_list, (0, self.start))
        came_from = {}
        g_score = {self.start: 0}

        while open_list:
            current = heapq.heappop(open_list)[1]
            self.explored.append(current)

            if current == self.goal:
                return self.reconstruct_path(came_from, current)

            for direction in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                neighbor = (current[0] + direction[0], current[1] + direction[1])
                if 0 <= neighbor[0] < self.rows and 0 <= neighbor[1] < self.cols and self.maze[neighbor] == 0:
                    if neighbor not in g_score or g_score[current] + 1 < g_score[neighbor]:
                        came_from[neighbor] = current
                        g_score[neighbor] = g_score[current] + 1
                        heapq.heappush(open_list, (self.manhattan_distance(neighbor, self.goal), neighbor))

        return None  # No path found

    def reconstruct_path(self, came_from, current):
        path = []
        while current in came_from:
            path.append(current)
            current = came_from[current]
        return path[::-1]  # Return reversed path

    def draw_maze(self):
        for r in range(self.rows):
            for c in range(self.cols):
                if self.maze[r, c] == 1:
                    color = 'black'  # Wall
                else:
                    color = 'white'  # Open path
                self.canvas.create_rectangle(c * self.cell_size, r * self.cell_size,
                                              (c + 1) * self.cell_size, (r + 1) * self.cell_size,
                                              fill=color, outline='gray')

    def draw_explored(self):
        for (x, y) in self.explored:
            self.canvas.create_rectangle(y * self.cell_size, x * self.cell_size,
                                          (y + 1) * self.cell_size, (x + 1) * self.cell_size,
                                          fill='yellow')

    def draw_path(self):
        for (x, y) in self.path:
            self.canvas.create_rectangle(y * self.cell_size, x * self.cell_size,
                                          (y + 1) * self.cell_size, (x + 1) * self.cell_size,
                                          fill='green')

    def solve_maze(self):
        self.path = self.greedy_best_first_search()
        self.draw_explored()
        if self.path:
            self.draw_path()
            self.root.after(1000, self.show_message, "Path found!")
        else:
            self.root.after(1000, self.show_message, "No path found.")

    def show_message(self, message):
        messagebox.showinfo("Result", message)
        self.root.quit()

# Example maze and usage
maze = np.array([
    [0, 1, 0, 0, 0],
    [0, 1, 1, 1, 0],
    [0, 0, 0, 1, 0],
    [1, 1, 0, 0, 0],
    [0, 0, 0, 1, 0]
])

start = (0, 0)
goal = (4, 4)

app = MazeSolver(maze, start, goal)
app.root.mainloop()
