from entities.mobile_entity import MobileEntity

class Herbivore(MobileEntity):

    def __init__(self, col, row, config):
        super().__init__(col, row, config=config, typ="h", food="p")

