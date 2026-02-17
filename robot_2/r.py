import numpy as np
import tkinter as tk
from tkinter import Canvas
import heapq

# Define grid size, start, goal, and obstacles
grid_size = (10, 10, 10)
obstacles = [(2, 2, 2), (3, 3, 3), (4, 4, 4), (5, 5, 5)]
start = (0, 0, 0)
goal = (9, 9, 9)

class Node:
    def __init__(self, position, parent=None):
        self.position = position
        self.parent = parent
        self.heuristic = 0

    def __lt__(self, other):
        return self.heuristic < other.heuristic

def heuristic(a, b):
    return np.linalg.norm(np.array(a) - np.array(b))

def get_neighbors(node, grid_size):
    neighbors = []
    for dx, dy, dz in [(-1, 0, 0), (1, 0, 0), (0, -1, 0), (0, 1, 0), (0, 0, -1), (0, 0, 1)]:
        new_position = (node.position[0] + dx, node.position[1] + dy, node.position[2] + dz)
        if (0 <= new_position[0] < grid_size[0] and 
            0 <= new_position[1] < grid_size[1] and 
            0 <= new_position[2] < grid_size[2] and 
            new_position not in obstacles):
            neighbors.append(new_position)
    return neighbors

def gbfs(start, goal, grid_size):
    start_node = Node(start)
    goal_node = Node(goal)
    
    open_list = []
    closed_set = set()
    explored_nodes = []

    heapq.heappush(open_list, start_node)
    
    while open_list:
        current_node = heapq.heappop(open_list)
        explored_nodes.append(current_node.position)
        
        if current_node.position == goal_node.position:
            path = []
            while current_node:
                path.append(current_node.position)
                current_node = current_node.parent
            return path[::-1], explored_nodes
        
        closed_set.add(current_node.position)

        for neighbor_position in get_neighbors(current_node, grid_size):
            if neighbor_position in closed_set:
                continue

            neighbor_node = Node(neighbor_position, current_node)
            neighbor_node.heuristic = heuristic(neighbor_position, goal_node.position)

            if neighbor_node not in open_list:
                heapq.heappush(open_list, neighbor_node)

    return None, explored_nodes

class PathfindingApp:
    def __init__(self, master, grid_size, explored_nodes, path):
        self.master = master
        self.grid_size = grid_size
        self.explored_nodes = explored_nodes
        self.path = path
        self.canvas = Canvas(master, width=500, height=500)
        self.canvas.pack()
        self.draw_grid()

    def draw_grid(self):
        cell_size = 30
        # Draw explored nodes
        for node in self.explored_nodes:
            self.draw_cube(node, 'blue', cell_size)
        
        # Draw path
        if self.path:
            for node in self.path:
                self.draw_cube(node, 'red', cell_size)

        # Draw start and goal
        self.draw_cube(start, 'green', cell_size)
        self.draw_cube(goal, 'yellow', cell_size)

    def draw_cube(self, position, color, size):
        x, y, z = position
        # Translate 3D coordinates to 2D for the canvas
        x2d = x * size + size // 2
        y2d = y * size + size // 2
        self.canvas.create_rectangle(x2d, y2d, x2d + size, y2d + size, fill=color)

if __name__ == "__main__":
    path, explored_nodes = gbfs(start, goal, grid_size)

    root = tk.Tk()
    app = PathfindingApp(root, grid_size, explored_nodes, path)
    root.title("3D Pathfinding Visualization")
    root.mainloop()
