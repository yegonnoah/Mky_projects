import tkinter as tk
import math
import random
from queue import PriorityQueue

# Constants
CELL_SIZE = 40
GRID_WIDTH = 10
GRID_HEIGHT = 10

# Directions for 8 possible movements (including diagonals)
DIRECTIONS = [
    (0, 1),   # Right
    (1, 0),   # Down
    (0, -1),  # Left
    (-1, 0),  # Up
    (1, 1),   # Down-Right
    (1, -1),  # Down-Left
    (-1, 1),  # Up-Right
    (-1, -1)  # Up-Left
]

class Node:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.g = 0  # Cost from start to this node
        self.h = 0  # Heuristic cost to goal
        self.parent = None

    def f(self):
        return self.g + self.h

    # Add comparison method for PriorityQueue
    def __lt__(self, other):
        return self.f() < other.f()

def heuristic(a, b):
    # Euclidean distance
    return math.sqrt((a.x - b.x) ** 2 + (a.y - b.y) ** 2)

def is_within_bounds(x, y):
    return 0 <= x < GRID_WIDTH and 0 <= y < GRID_HEIGHT

def is_obstacle(x, y, grid):
    return grid[y][x] == 1  # 1 represents an obstacle

def gbfs(start, goal, grid):
    open_set = PriorityQueue()
    start_node = Node(start[0], start[1])
    goal_node = Node(goal[0], goal[1])
    
    open_set.put((0, start_node))
    explored = set()
    
    while not open_set.empty():
        current = open_set.get()[1]
        explored.add((current.x, current.y))

        if (current.x, current.y) == (goal_node.x, goal_node.y):
            path = []
            while current:
                path.append((current.x, current.y))
                current = current.parent
            return path[::-1], explored

        for direction in DIRECTIONS:
            neighbor_x, neighbor_y = current.x + direction[0], current.y + direction[1]

            if is_within_bounds(neighbor_x, neighbor_y) and not is_obstacle(neighbor_x, neighbor_y, grid):
                neighbor = Node(neighbor_x, neighbor_y)
                neighbor.g = current.g + 1
                neighbor.h = heuristic(neighbor, goal_node)
                neighbor.parent = current

                if (neighbor.x, neighbor.y) not in explored:
                    open_set.put((neighbor.h, neighbor))

    return None, explored  # No path found

class GridVisualizer(tk.Tk):
    def __init__(self, grid, start, goal):
        super().__init__()
        self.grid = grid
        self.start = start
        self.goal = goal
        self.canvas = tk.Canvas(self, width=GRID_WIDTH * CELL_SIZE, height=GRID_HEIGHT * CELL_SIZE)
        self.canvas.pack()
        self.draw_grid()
        self.path, self.explored = gbfs(start, goal, grid)
        self.visualize()

    def draw_grid(self):
        for y in range(GRID_HEIGHT):
            for x in range(GRID_WIDTH):
                color = 'white' if self.grid[y][x] == 0 else 'black'
                self.canvas.create_rectangle(x * CELL_SIZE, y * CELL_SIZE,
                                             (x + 1) * CELL_SIZE, (y + 1) * CELL_SIZE,
                                             fill=color)

    def visualize(self):
        for x, y in self.explored:
            self.canvas.create_rectangle(x * CELL_SIZE, y * CELL_SIZE,
                                         (x + 1) * CELL_SIZE, (y + 1) * CELL_SIZE,
                                         fill='grey')

        if self.path:
            for x, y in self.path:
                self.canvas.create_rectangle(x * CELL_SIZE, y * CELL_SIZE,
                                             (x + 1) * CELL_SIZE, (y + 1) * CELL_SIZE,
                                             fill='green')
        self.mainloop()

def main():
    grid = [[0 if random.random() > 0.3 else 1 for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)]
    start = (0, 0)  # Top-left corner
    goal = (GRID_WIDTH - 1, GRID_HEIGHT - 1)  # Bottom-right corner

    # Ensure start and goal are not obstacles
    grid[start[1]][start[0]] = 0
    grid[goal[1]][goal[0]] = 0

    app = GridVisualizer(grid, start, goal)

if __name__ == "__main__":
    main()
