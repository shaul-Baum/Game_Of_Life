from collections import Counter


class AlertManager:

    def __init__(self,grid):
        self.rows = len(grid)
        self.cols = len(grid[0])
        self.total_cells = self.rows * self.cols
        self.messages = {"p": Counter(), "r": Counter(), "h": Counter(), "urgent": []}
        self.a ={
            1: "Dead because of time",
            2: "Devoured",
            3: "newborn"
        }
        self.summary ={}

    def step(self,typ,messages):
        for message in messages:
            self.messages[typ][message] += 1

    def screen_changes(self,grid):
        flat = [num for row in grid for num in row if num]
        count = Counter(flat)
        for i in ["p","h","r"]:
            if i not in count:
                self.messages["urgent"].append(f"{i} extinct")
            else:
                percentage = ( count[i]/self.total_cells)*100
                if percentage >= 90 or percentage <= 5:
                    self.messages["urgent"].append(f"{i} is {percentage} percent of the screen!!")

    def print_and_clear(self):
        if "2" in self.messages["h"]:
            print(f"A predator ate {self.messages["h"]["2"]} times a herbivore.")
        if len(self.messages["urgent"]) > 0:
            for msg in self.messages["urgent"]:
                print(msg)

    def alert_manager(self,step_count,grid):
        self.screen_changes(grid)
        self.summary[step_count] = self.messages.copy()
        self.print_and_clear()
        self.messages = {"p": Counter(), "r": Counter(), "h": Counter(), "urgent": []}

