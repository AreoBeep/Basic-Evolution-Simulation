import random
from move_helper import move_precise

def move(entity, dt=1.0, min_bound=1.0, max_bound=500.0):

    if entity.has_target != True:

        entity.target_x = random.randint(1, 500)
        entity.target_y = random.randint(1, 500)
        entity.has_target = True

        x_distance_remaning = entity.target_x - entity.x
        y_distance_remaning = entity.target_y - entity.y

        entity.x, entity.y = move_precise(
            entity.target_x, entity.x, entity.target_y, entity.y,
            x_distance_remaning, y_distance_remaning, entity.speed
        )

    else:

        x_distance_remaning = entity.target_x - entity.x
        y_distance_remaning = entity.target_y - entity.y

        entity.x, entity.y = move_precise(
            entity.target_x, entity.x, entity.target_y, entity.y,
            x_distance_remaning, y_distance_remaning, entity.speed
        )

        if abs(entity.x - entity.target_x) <= entity.speed and abs(entity.y - entity.target_y) <= entity.speed:
            entity.x = entity.target_x
            entity.y = entity.target_y
            entity.has_target = False
