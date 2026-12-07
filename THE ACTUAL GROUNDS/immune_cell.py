import random
import numpy as np
import time


## IMMUNE CELL BEHAVIOUR AND STUFF
class immune_cell:
    def __init__(self, starve_time=25.0):
        self.x = random.randint(0, 500)
        self.y = random.randint(0, 500)

        self.target_x = None
        self.target_y = None
        self.has_target = False

        if self.target_x == True:
            self.has_target = True
        else:
            self.has_target = False

        self.speed = random.uniform(0.3, 1.0)
        self.code = random.randint(0, 100)

        self.starve_timer = starve_time
        self.last_meal = time.perf_counter()

        self.cell_isdead = False

    def tick(self, dt):
        elapsed = (time.perf_counter() - self.last_meal)
        if elapsed >= self.starve_timer:
            self.cell_isdead = True
            return True
        return False