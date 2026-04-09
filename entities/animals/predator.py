from entities.mobile_entity import MobileEntity

class Predator(MobileEntity):

    def __init__(self, col, row, config):
        super().__init__(col, row, config=config, typ="r", food="h")

    def can_move_to(self,col,row):
        target = self.grid[col][row]

        if not target or target == "p":
            if target == "p":
                self.answer["changes"].append({(col, row): ("devoured", target)})
            return True

        if target == "r":
            self.newborn()
            self.answer["messages"].append("3")
            return False

        elif target == self.food:
            self.eat()
            self.answer["changes"].append({(col,row): ("devoured", target)})
            return True

        else:
            return False
