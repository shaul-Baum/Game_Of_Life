

class BaseEntity:

    def __init__(self,col,row,config,typ):
        self.col = col
        self.row = row
        self.typ =typ
        self.config = config
        self.is_alive = True
        self.answer = {"changes" : [], "messages" : []}
        self.grid = None

    def step(self, grid):
        self.answer = {"changes" : [], "messages" : []}
        self.grid = grid

        return self.answer
