import math
import pygame
import numpy as np
import immune_cell
import viruses
from clone import clone
import movement

pygame.init()
pygame.display.set_caption("Evolution Simulation")

screen = pygame.display.set_mode((500, 500))
clock = pygame.time.Clock()

all_cells = [immune_cell.immune_cell() for _ in range(3)]
all_viruses = [viruses.virus() for _ in range(3)]

running = True
show_path_lines = False

while running:

    ## CLOSING OF WINDOW
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((20, 24, 30))

    dt = clock.tick(60) / 1000.0
    new_cells = []


    ## IMMUNE CELL OPERATIONS
    for cell in all_cells:

        if not cell.cell_isdead:
            pygame.draw.circle(screen, (15, 255, 15), (int(cell.x), int(cell.y)), 8)
            if cell.target_x is not None and cell.target_y is not None and show_path_lines == True:
                pygame.draw.line(
                    screen, (155, 155, 155), (int(cell.x), (int(cell.y))), (int(cell.target_x), int(cell.target_y)), 2,
                )


            cell.tick(dt)

            tolerance = 5
            chase_radius = 100.0
            target_virus = None
            best_dist = float("inf")

            for virus in all_viruses: ## CHASE VIRUSES
                if abs(cell.code - virus.code) <= tolerance:
                    dist = math.hypot(virus.x - cell.x, virus.y - cell.y)
                    if dist <= chase_radius and dist < best_dist:
                        best_dist = dist
                        target_virus = virus

            if target_virus is not None:
                cell.target_x = target_virus.x
                cell.target_y = target_virus.y
                cell.has_target = True
                movement.move(cell)
            else:
                if getattr(cell, "chasing", False):
                    cell.has_target = False
                    cell.chasing = False
                movement.move(cell)


    all_cells = [cell for cell in all_cells if not cell.cell_isdead]

    new_viruses = []

    ## VIRUS OPERATIONS
    for virus in all_viruses:

        pygame.draw.circle(screen, (255, 0, 0), (int(virus.x), int(virus.y)), 8)

        if virus.target_x is not None and virus.target_y is not None and show_path_lines == True:
            pygame.draw.line(
                screen, (0, 0, 0), (int(virus.x), (int(virus.y))), (int(virus.target_x), int(virus.target_y)), 2,
            )

        movement.move(virus)

        spawned = virus.tick(dt)
        if spawned != None:
            new_viruses.append(spawned)

        kill_tolerance = 8
        for cell in all_cells:
            difference = abs(virus.code - cell.code)
            if abs(virus.x - cell.x) <= kill_tolerance and abs(virus.y - cell.y) <= kill_tolerance and difference <= 50:
                virus.cell_isdead = True
                cloned_cell = clone(cell.__class__, cell.x, cell.y, cell.speed, cell.code)
                new_cells.append(cloned_cell)


    ## ALL ABOUT NUMBERS OF IMMUNE CELLS AND VIRUSES IN THE SIMULATION
    all_cells.extend(new_cells)
    if len(all_cells) > 8:
        all_cells = all_cells[:8] #MAX CELLS

    all_viruses.extend(new_viruses)
    if len(all_viruses) > 8:
        all_viruses = all_viruses[:8] #MAX VIRUSES
    all_viruses = [virus for virus in all_viruses if not virus.cell_isdead]

    while len(all_cells) < 3: #MIN CELLS
        all_cells.append(immune_cell.immune_cell()) 

    while len(all_viruses) < 3: #MIN VIRUSES
        all_viruses.append(viruses.virus())


    pygame.display.flip()