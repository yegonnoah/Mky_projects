import tkinter as tk
import numpy as np
import math
import random
from queue import PriorityQueue

# Constants for grid size
GRID_SIZE_X = 10
GRID_SIZE_Y = 10
GRID_SIZE_Z = 10
CELL_SIZE = 30

# Define a simple 3D environment
class Grid3D:
    def __init__(self, size_x, size_y, size_z):
        self.size_x = size_x
        self.size_y = size_y
        self.size_z = size_z
        self.grid = np.zeros((size_x, size_y, size_z), dtype=int)  # 0 for free space
        self.obstacles = []

    def add_obstacle(self, x, y, z):
        self.grid[x, y, z] = 1  # 1 for obstacle
        self.obstacles.append((x, y, z))

    def is_free(self, x, y, z):
        return 0 <= x < self.size_x and 0 <= y < self.size_y and 0 <= z < self.size_z and self.grid[x, y, z] == 0

# Heuristic function: Euclidean distance
def heuristic(a, b):
    return math.sqrt((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 + (a[2] - b[2]) ** 2)

# Greedy Best-First Search algorithm
def gbfs(start, goal, grid):
    open_set = PriorityQueue()
    open_set.put((0, start))
    came_from = {}
    cost_so_far = {start: 0}
    explored_nodes = []

    while not open_set.empty():
        current = open_set.get()[1]
        explored_nodes.append(current)

        # If the goal is reached
        if current == goal:
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            path.reverse()  # Return reversed path
            return path, explored_nodes

        # Explore neighbors
        for dx, dy, dz in [(-1, 0, 0), (1, 0, 0), (0, -1, 0), (0, 1, 0), (0, 0, -1), (0, 0, 1)]:
            neighbor = (current[0] + dx, current[1] + dy, current[2] + dz)
            if grid.is_free(*neighbor) and neighbor not in cost_so_far:
                cost_so_far[neighbor] = cost_so_far[current] + 1
                priority = heuristic(goal, neighbor)
                open_set.put((priority, neighbor))
                came_from[neighbor] = current

    return None, explored_nodes  # No path found

# Visualization using Tkinter
class App:
    def __init__(self, master):
        self.master = master
        self.master.title("Robot PathFinding")
        self.canvas = tk.Canvas(master, width=GRID_SIZE_X * CELL_SIZE, height=GRID_SIZE_Y * CELL_SIZE)
        self.canvas.pack()
        self.grid = Grid3D(GRID_SIZE_X, GRID_SIZE_Y, GRID_SIZE_Z)
        self.start = (0, 0, 0)
        self.goal = (9, 9, 9)
        self.path = []
        self.explored_nodes = []

        # Adding obstacles randomly
        for _ in range(20):
            x, y, z = random.randint(0, GRID_SIZE_X-1), random.randint(0, GRID_SIZE_Y-1), random.randint(0, GRID_SIZE_Z-1)
            self.grid.add_obstacle(x, y, z)

        # Run GBFS and visualize the path
        self.path, self.explored_nodes = gbfs(self.start, self.goal, self.grid)
        self.draw_grid()
        self.draw_path()
        self.draw_explored()

    def draw_grid(self):
        for x in range(GRID_SIZE_X):
            for y in range(GRID_SIZE_Y):
                for z in range(GRID_SIZE_Z):
                    color = "white" if self.grid.is_free(x, y, z) else "black"
                    self.canvas.create_rectangle(x * CELL_SIZE, y * CELL_SIZE,
                                                 (x + 1) * CELL_SIZE, (y + 1) * CELL_SIZE,
                                                 fill=color)

    def draw_path(self):
        if self.path:
            for x, y, z in self.path:
                self.canvas.create_rectangle(x * CELL_SIZE, y * CELL_SIZE,
                                             (x + 1) * CELL_SIZE, (y + 1) * CELL_SIZE,
                                             fill="green")

    def draw_explored(self):
        for x, y, z in self.explored_nodes:
            if (x, y, z) not in self.path:  # Only color if not part of the path
                self.canvas.create_rectangle(x * CELL_SIZE, y * CELL_SIZE,
                                             (x + 1) * CELL_SIZE, (y + 1) * CELL_SIZE,
                                             fill="lightblue")

        # Draw start and goal points
        sx, sy, sz = self.start
        gx, gy, gz = self.goal
        self.canvas.create_rectangle(sx * CELL_SIZE, sy * CELL_SIZE,
                                     (sx + 1) * CELL_SIZE, (sy + 1) * CELL_SIZE,
                                     fill="green", outline="black")
        self.canvas.create_rectangle(gx * CELL_SIZE, gy * CELL_SIZE,
                                     (gx + 1) * CELL_SIZE, (gy + 1) * CELL_SIZE,
                                     fill="yellow", outline="black")

# Run the application
if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()
