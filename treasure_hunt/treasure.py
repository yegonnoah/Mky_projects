import tkinter as tk
import random
import time
from queue import PriorityQueue

# Constants
GRID_SIZE = 10
CELL_SIZE = 40
OBSTACLE_COUNT = 15
UPDATE_INTERVAL = 1000  # milliseconds

class Grid:
    def __init__(self, master):
        self.master = master
        self.canvas = tk.Canvas(master, width=GRID_SIZE * CELL_SIZE, height=GRID_SIZE * CELL_SIZE)
        self.canvas.pack()
        
        self.start = (0, 0)
        self.goal = (GRID_SIZE - 1, GRID_SIZE - 1)
        self.obstacles = self.place_obstacles()
        self.path = []
        self.robot_position = self.start
        self.searching = True

        self.draw_grid()
        self.update_obstacles()

    def draw_grid(self):
        self.canvas.delete("all")
        for x in range(GRID_SIZE):
            for y in range(GRID_SIZE):
                color = 'white'
                if (x, y) == self.start:
                    color = 'blue'
                elif (x, y) == self.goal:
                    color = 'gold'
                elif (x, y) in self.obstacles:
                    color = 'black'
                elif (x, y) in self.path:
                    color = 'green'
                
                self.canvas.create_rectangle(x * CELL_SIZE, y * CELL_SIZE,
                                              (x + 1) * CELL_SIZE, (y + 1) * CELL_SIZE,
                                              fill=color)

    def place_obstacles(self):
        obstacles = set()
        while len(obstacles) < OBSTACLE_COUNT:
            x = random.randint(0, GRID_SIZE - 1)
            y = random.randint(0, GRID_SIZE - 1)
            if (x, y) != self.start and (x, y) != self.goal:
                obstacles.add((x, y))
        return obstacles

    def manhattan_distance(self, a, b):
        return abs(a[0] - b[0]) + abs(a[1] - b[1])

    def gbfs(self):
        queue = PriorityQueue()
        visited = set()
        queue.put((0, self.start))
        came_from = {}

        while not queue.empty() and self.searching:
            current = queue.get()[1]

            if current == self.goal:
                self.reconstruct_path(came_from, current)
                return

            visited.add(current)
            for neighbor in self.get_neighbors(current):
                if neighbor not in visited and neighbor not in self.obstacles:
                    priority = self.manhattan_distance(neighbor, self.goal)
                    queue.put((priority, neighbor))
                    came_from[neighbor] = current

            self.robot_position = current
            self.path.append(current)
            self.draw_grid()
            self.master.update()
            time.sleep(0.2)

    def get_neighbors(self, position):
        x, y = position
        neighbors = []
        if x > 0:
            neighbors.append((x - 1, y))
        if x < GRID_SIZE - 1:
            neighbors.append((x + 1, y))
        if y > 0:
            neighbors.append((x, y - 1))
        if y < GRID_SIZE - 1:
            neighbors.append((x, y + 1))
        return neighbors

    def reconstruct_path(self, came_from, current):
        while current in came_from:
            self.path.append(current)
            current = came_from[current]
        self.path.reverse()
        self.draw_grid()

    def update_obstacles(self):
        if self.searching:
            new_obstacles = self.place_obstacles()
            self.obstacles = new_obstacles
            self.draw_grid()
            self.master.after(UPDATE_INTERVAL, self.update_obstacles)

if __name__ == "__main__":
    root = tk.Tk()
    grid = Grid(root)
    grid.gbfs()
    root.mainloop()
