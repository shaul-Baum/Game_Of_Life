import random
from entities.base_entity import BaseEntity

class MobileEntity(BaseEntity):

    def __init__(self, col, row, config, typ,food):
        super().__init__(col, row, config, typ)

        self.lifespan = self.config['lifespan']
        self.sight_radius = self.config['sight_radius']
        self.cooldown_time = self.config['reproduction_cooldown']

        self.remaining_life = self.lifespan
        self.cooldown_timer = 0
        self.food = food

    def step(self, grid):
        self.answer = {"changes" : [], "messages" : []}
        self.grid = grid
        if self.remaining_life <= 0:
            self.answer["messages"].append("1")
            self.die()
            return self.answer
        self.remaining_life -= 1
        if self.cooldown_timer > 0:
            self.cooldown_timer -= 1

        target_plant = self.find_closest_plant()
        if target_plant:
            self.move_towards(target_plant)
        else:
            self.move_randomly()
        return self.answer

    def find_closest_plant(self):
        closest_dist = float('inf')
        target_pos = None

        for dx in range(-self.sight_radius, self.sight_radius + 1):
            for dy in range(-self.sight_radius, self.sight_radius + 1):
                if dx == 0 and dy == 0:
                    continue

                check_x, check_y = self.col + dx, self.row + dy

                if 0 <= check_x < len(self.grid) and 0 <= check_y < len(self.grid[0]):
                    if self.grid[check_x][check_y] == self.food:
                        dist = max(abs(dx), abs(dy))
                        if  dist < closest_dist:
                            closest_dist = dist
                            target_pos = (check_x, check_y)

        return target_pos

    def move_towards(self, target_pos):
        dx = 1 if target_pos[0] > self.col else -1 if target_pos[0] < self.col else 0
        dy = 1 if target_pos[1] > self.row else -1 if target_pos[1] < self.row else 0

        new_x, new_y = self.col + dx, self.row + dy
        if self.can_move_to(new_x, new_y):
            self.answer["changes"].append({(self.col, self.row): None})
            self.col, self.row = new_x, new_y
            self.answer["changes"].append({(self.col, self.row): self.typ})
        return self.answer

    def move_randomly(self):
        possible_moves = []
        for dx in [-1, 0, 1]:
            for dy in [-1, 0, 1]:
                if dx == 0 and dy == 0:
                    continue

                new_x = self.col + dx
                new_y = self.row + dy

                if 0 <= new_x < len(self.grid) and 0 <= new_y < len(self.grid[0]):
                    if self.grid[new_x][new_y] is None:
                        possible_moves.append((new_x, new_y))

        if possible_moves:
            new_x, new_y = random.choice(possible_moves)

            self.answer["changes"].append({(self.col, self.row): None})
            self.col, self.row = new_x, new_y
            self.answer["changes"].append({(self.col, self.row): self.typ})

        return self.answer

    def newborn(self):
        if self.cooldown_timer <= 0:
            for dx in [-1, 0, 1]:
                for dy in [-1, 0, 1]:
                    if dx == 0 and dy == 0:
                        continue

                    new_x = self.col + dx
                    new_y = self.row + dy

                    if 0 <= new_x < len(self.grid) and 0 <= new_y < len(self.grid[0]):
                        if self.grid[new_x][new_y] is None:
                            self.answer["changes"].append({(new_x,new_y):("newborn",self.typ)})
                            self.cooldown_timer = self.cooldown_time
                            return self.answer
        else:
            return False

    def can_move_to(self,col,row):
        target = self.grid[col][row]

        if not target:
            return True
        if target == self.typ:
            self.newborn()
            self.answer["messages"].append("3")
            return False
        elif target == self.food:
            self.eat()
            self.answer["changes"].append({(col, row): ("devoured", target)})

            return True
        else:
            return False

    def eat(self):
        self.remaining_life = self.lifespan

    def die(self):
        self.is_alive = False
        self.answer["changes"].append({(self.col, self.row): None})

    def __str__(self):
        return self.typ.upper()