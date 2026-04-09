from entities.base_entity import BaseEntity

class Plant(BaseEntity):

    def __init__(self, col, row, config, typ = "p"):
        super().__init__(col, row, config , typ)
        self.lifespan = config['lifespan']
        self.age = 0

    def step(self,grid =None):
        self.answer = {"changes" : [], "messages" : []}

        if self.age >= self.lifespan:
            self.answer["messages"].append("1")

            self.answer["changes"] = self.die()
            return self.answer
        self.age += 1
        return  self.answer

    def die(self):
        self.is_alive = False
        return [{(self.col, self.row): None}]

    def __str__(self):
        return "P"