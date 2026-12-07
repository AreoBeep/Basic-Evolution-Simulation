import random
import numpy as np
import time
from clone import clone


## IMMUNE CELL BEHAVIOUR AND STUFF
class virus:
    def __init__(self, survive_time=15.0):
        self.x = random.randint(0, 500)
        self.y = random.randint(0, 500)

        self.target_x = None
        self.target_y = None
        self.has_target = False

        if self.target_x == True:
            self.has_target = True
        else:
            self.has_target = False

        self.speed = random.uniform(0.5, 1.2)
        self.code = random.randint(0, 100)

        self.survive_timer = survive_time
        self.born = time.perf_counter()

        self.cell_isdead = False

    def tick(self, dt):
        elapsed = (time.perf_counter() - self.born)

        if elapsed >= self.survive_timer:
            self.born = time.perf_counter()

            return clone(self.__class__, self.x, self.y, self.speed, self.code)
        
        return None

