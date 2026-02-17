import tkinter as tk
import math
import random


class Node:
    def __init__(self, name, x, y):
        self.name = name
        self.x = x
        self.y = y
        self.adjacent = []
    
    def add_edge(self, node):
        self.adjacent.append(node)

    def heuristic(self, other):
        return math.sqrt((self.x - other.x) ** 2 + (self.y - other.y) ** 2)

# Greedy Best-First Search function
def greedy_best_first_search(start, goal):
    explored = []
    frontier = [start]
    path = []

    while frontier:
        # Sort frontier by heuristic
        frontier.sort(key=lambda node: node.heuristic(goal))
        current = frontier.pop(0)
        explored.append(current)

        if current == goal:
            path.append(current)
            while current:
                for parent in explored:
                    if current in parent.adjacent:
                        path.append(parent)
                        current = parent
                        break
                else:
                    break
            return path[::-1], explored  # Return reversed path and explored cities

        for neighbor in current.adjacent:
            if neighbor not in explored and neighbor not in frontier:
                frontier.append(neighbor)

    return None, explored  # No path found

# Visualization class
class CityMap:
    def __init__(self, master):
        self.master = master
        self.master.title("City Navigation with GBFS")

        # Create a canvas
        self.canvas = tk.Canvas(master, width=600, height=450, bg='white')
        self.canvas.pack()

        # Example cities
        self.cities = {
            "A": Node("A", 100, 200),
            "B": Node("B", 200, 100),
            "C": Node("C", 300, 200),
            "D": Node("D", 200, 300),
            "E": Node("E", 400, 300)
        }

        # Define edges
        self.cities["A"].add_edge(self.cities["B"])
        self.cities["A"].add_edge(self.cities["D"])
        self.cities["B"].add_edge(self.cities["C"])
        self.cities["B"].add_edge(self.cities["D"])
        self.cities["C"].add_edge(self.cities["E"])
        self.cities["D"].add_edge(self.cities["E"])

        # Draw cities
        self.draw_cities()

    def draw_cities(self):
        for city in self.cities.values():
            x, y = city.x, city.y
            self.canvas.create_oval(x-10, y-10, x+10, y+10, fill='blue')
            self.canvas.create_text(x, y, text=city.name)

    def visualize_search(self, start_name, goal_name):
        start = self.cities[start_name]
        goal = self.cities[goal_name]
        path, explored = greedy_best_first_search(start, goal)

        # Highlight explored cities
        for city in explored:
            x, y = city.x, city.y
            self.canvas.create_oval(x-10, y-10, x+10, y+10, fill='yellow')

        # Highlight path
        if path:
            for i in range(len(path)-1):
                self.canvas.create_line(path[i].x, path[i].y, path[i+1].x, path[i+1].y, fill='red', width=3)

# Main function to run the application
if __name__ == "__main__":
    root = tk.Tk()
    city_map = CityMap(root)

    # Start and goal cities
    start_city = "B"
    goal_city = "D"

    # Visualize the search
    city_map.visualize_search(start_city, goal_city)

    root.mainloop()
