from collections import Counter


class AlertManager:

    def __init__(self,grid):
        if len(grid) > 0 and len(grid[0]) > 0:
            self.rows = len(grid)
            self.cols = len(grid[0])
            self.total_cells = self.rows * self.cols
        else:
            return
        self.population_by_step = {0: self.count_entities(grid)}
        self.messages = {"p": Counter(), "r": Counter(), "h": Counter(), "urgent": []}
        self.event_descriptions ={
            1: "Dead because of time",
            2: "Devoured",
            3: "newborn"
        }
        self.events_by_step ={}

    def step(self,typ,messages):
        for message in messages:
            self.messages[typ][message] += 1
        return

    def count_entities(self,grid):
        flat = [cell for row in grid for cell in row if cell]
        count = Counter(flat)
        return count

    def analyze_population_changes(self,grid,step_count):
        count = self.count_entities(grid)
        self.population_by_step[step_count] = count
        for i in ["p","h","r"]:
            if i not in count:
                self.messages["urgent"].append(f"{i} extinct")
            else:
                percentage = ( count[i]/self.total_cells)*100
                if percentage >= 90 or percentage <= 5:
                    self.messages["urgent"].append(f"{i} is {percentage} percent of the screen!!")
        return

    def print_and_clear(self):
        if "2" in self.messages["h"]:
            print(f"A predator ate {self.messages["h"]["2"]} times a herbivore.")
        if len(self.messages["urgent"]) > 0:
            for msg in self.messages["urgent"]:
                print(msg)
        return

    def run_step_analysis(self,step_count,grid):
        self.analyze_population_changes(grid,step_count)
        self.events_by_step[step_count] = self.messages.copy()
        self.print_and_clear()
        self.messages = {"p": Counter(), "r": Counter(), "h": Counter(), "urgent": []}
        return

    def get_data(self):
        return self.population_by_step,self.events_by_step
