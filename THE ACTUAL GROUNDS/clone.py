import random
import numpy as np

##Clone a virus or immune cell
def clone(entity_cls, p_x, p_y, p_speed, p_code):
    child = entity_cls()
    decider = random.randint(1, 2) ## Decides clone or mutate

    if decider == 1: # Clone
        child.x = p_x + 5
        child.y = p_y + 5

        child.speed = p_speed
        child.code = p_code

    else: # Mutate
        decider_2 = random.randint(1, 2) # Shld mutation add to code or subtract from it

        if decider_2 == 1: ## Add to the code
            child.x = p_x + 5
            child.y = p_y + 5

            child.speed = p_speed + random.uniform(0.3, 0.6)
            child.code = p_code + random.randint(3, 10)
            child.code = np.clip(child.code, 1, 100)

        else: # #Subtract from the code
            child.x = p_x + 5
            child.y = p_y + 5

            child.speed = p_speed - random.uniform(0.3, 0.6)
            child.code = p_code - random.randint(3, 10)
            child.code = np.clip(child.code, 1, 100)

    child.speed = np.clip(child.speed, 0.2, 5.0)
    child.x = np.clip(child.x, 1, 500)
    child.y = np.clip(child.y, 1, 500)

    child.has_target = False
    child.target_x = None
    child.target_y = None

    return child