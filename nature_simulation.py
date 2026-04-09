import yaml
import random

from entities.animals.herbivore import Herbivore
from entities.plant_entities import Plant
from entities.animals.predator import Predator
from entities.base_entity import BaseEntity

from alert_manager import AlertManager


class SimulationManager:

    def __init__(self, file_path, screen):
        self.config = {}
        self.load_config(file_path)

        self.grid = screen
        self.entities_list = []
        self.home_screen(screen)
        self.alert_manager = AlertManager(self.grid)

    def display_grid(self):

        for row in self.grid:
            printable_row = [str(cell) if cell is not None else "." for cell in row]
            print(" ".join(printable_row))
        print("______________________________________________________________")

    def load_config(self, file_path):

        with open(file_path, "r") as f:
            config = yaml.safe_load(f)
        self.config['steps'] = config['simulation']['steps']
        self.config['h'] = config['entities']['herbivore']
        self.config['p'] = config['entities']['plant']
        self.config['r'] = config['entities']['predator']
        return

    def home_screen(self, screen):

        for r_idx, row in enumerate(screen):
            for c_idx, char in enumerate(row):
                entity = None

                if char == 'h':
                    entity = Herbivore(c_idx, r_idx, self.config['h'])
                elif char == 'r':
                    entity = Predator(c_idx, r_idx, self.config['r'])
                elif char == 'p':
                    entity = Plant(c_idx, r_idx, self.config['p'])
                elif char == 's':
                    entity = BaseEntity(c_idx, r_idx,config=None ,typ='s')

                if entity:
                    self.entities_list.append(entity)

        print("Initial simulation grid loaded successfully.")
        return

    def adding_random_plants(self):

        lis = []
        for row_index, row in enumerate(self.grid):
            for col_index, value in enumerate(row):
                if not value:
                    lis.append((row_index,col_index))
        num_to_add = min(4, len(lis))
        if num_to_add > 0:
            new_locations = random.sample(lis, num_to_add)

            for r_idx, c_idx in new_locations:
                new_plant = Plant(c_idx, r_idx, self.config['p'])
                self.grid[r_idx][c_idx] = 'p'
                self.entities_list.append(new_plant)

    def run_simulation(self):

        print("Home screen:")
        self.display_grid()
        for step_num in range(self.config['steps']):
            print(f"Step {step_num + 1}:")
            self.execute_step()
            self.display_grid()
            self.adding_random_plants()
            self.alert_manager.alert_manager(step_num,self.grid)
            self.entities_list = [e for e in self.entities_list if e.is_alive]
            input()

    def execute_step(self):

        new_borns = []
        for entity in self.entities_list:
            if hasattr(entity, 'is_alive') and not entity.is_alive:
                continue

            answer = entity.step(self.grid)
            messages = answer["messages"]
            self.alert_manager.step(entity.typ,messages)
            changes =answer["changes"]
            for change in changes:
                for pos, val in change.items():
                    if not isinstance(val, tuple):
                        self.grid[pos[0]][pos[1]] = val
                    else:
                        task , val = val
                        if task == "newborn":
                            self.grid[pos[0]][pos[1]] = val
                            if val == 'r':
                                new_borns.append(Predator(pos[0], pos[1], self.config['r']))
                            elif val == 'h':
                                new_borns.append(Herbivore(pos[0], pos[1], self.config['h']))
                        elif task == "devoured":
                            self.alert_manager.step(val,["2"])
                            for entity_to_kill in self.entities_list:
                                if entity_to_kill.col == pos[1] and entity_to_kill.row == pos[0] and entity_to_kill.typ == val:
                                    entity_to_kill.is_alive = False
                                    break


        self.entities_list.extend(new_borns)
        return

file_path = "config.YAML"
screen = [
    ['s', 'h', None, 'p', None, 'r', 'p', None, 'h', 's'],
    [None, 'h', None, 'r', None, 'r', None, None, 'h', None],
    ['r', None, 'p', None, 'h', None, 'h', 'p', None, 'r'],
    ['p', None, 'h', 's', 's', None, 'r', None, 'h', 'p'],
    ['h', None, 'r', 's', 's', 'h', 'h', 'r', None, None],
    [None, 'h', None, 'r', 'h', None, 'r', None, 'p', 'h'],
    ['r', None, 'r', 'p', None, 'p', None, 'h', None, None],
    ['p', 'h', 'r', None, 'h', 'r', None, 'h', 'r', 'p'],
    [None, 'h', None, 'r', 'p', None, 'r', None, 'h', None],
    ['s', 'r', 'p', None, 'h', 'p', None, 'h', None, 's']
]
a = SimulationManager(file_path, screen)
a.run_simulation()