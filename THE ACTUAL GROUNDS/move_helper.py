import numpy as np

def move_precise(target_x, x, target_y, y, x_dist_remaining, y_dist_remaining, speed):

    if target_x < x:
        x = x - speed
        if target_y < y:
            y = y - speed
        elif abs(y_dist_remaining) < speed:
            y = target_y
        else:
            y = y + speed

    elif abs(x_dist_remaining) < speed:
        x = target_x
        if target_y < y:
            y = y - speed
        elif abs(y_dist_remaining) < speed:
            y = target_y
        else:
            y = y + speed

    else:
        x = x + speed
        if target_y < y:
            y = y - speed
        elif abs(y_dist_remaining) < speed:
            y = target_y
        else:
            y = y + speed

    x = np.clip(x, 1, 500)
    y = np.clip(y, 1, 500)

    return x, y