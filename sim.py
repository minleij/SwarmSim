import random
import pygame
from world import World
from sim_utils import Coord
from agents import Agent

# Define the colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
LIGHT_BLUE = (173, 216, 230)  # Light blue color for the range circle
world_size = 100

def main():
    # Here the world preset can be defined
    world = World('medium_square')  # presets = ['small_square', 'medium_square', 'large_square',
                                            #   'labyrinth_small', 'labyrinth_medium', 'labyrinth_large']

    #Here the nr of agents can be defined
    num_agents = 5
    #instatiate pygame
    pygame.init()
    #define size of screens
    screen = pygame.display.set_mode((1100, 720))
    clock = pygame.time.Clock()
    running = True
    dt = 0

    agents = []
    #Place agents in lower left corner of map
    while len(agents) < num_agents:
        fourth_quadrant_x = (world.border_rect.right-world.border_rect.left)*0.25+world.border_rect.left
        fourth_quadrant_y = world.border_rect.bottom-(world.border_rect.bottom-world.border_rect.top)*0.25

        x = random.randint(world.border_rect.left+50, fourth_quadrant_x )
        y = random.randint(fourth_quadrant_y, world.border_rect.bottom-50)

        if world.is_inside((x, y)):
            agents.append(Agent(f"Agent{len(agents)}", x, y))

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        world.draw(screen)
        for agent in agents:
            # Only move if the new position is inside the world
            old_pos = agent.position.copy()
            agent.move(dt)
            if not world.is_inside(agent.position):
                agent.position = old_pos
            agent.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60) / 1000

if __name__ == "__main__":
    main()