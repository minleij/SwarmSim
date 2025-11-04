#This file defines agents
import pygame
import random
from sim_utils import Coord

class Agent:
    DIRS = {
        N:(0,-1),
        #NE: (-1,1), # = N + E 
        E: (1,0),   # = NE - N
        #SE: (1,1),  # = E + S 
        S: (0,1),   # = SE - E 
        #SW: (1,-1),
        W:(-1,0),
        #NW: (-1,-1)
    }

    SRID = {
        (0,-1): N,
        #(-1,1): NE,
        (1,0): E,
        #(1,1):SE,
        (0,1):S,
        #(1,-1):SW,
        (-1,0):W,
        #(-1,-1):NW
    }
    def __init__(self, name, x, y):
        self.name = name
        self.position = pygame.Vector2(x, y)
        # Generate a random color for this agent
        self.color = (
            random.randint(50, 255),  # Red component
            random.randint(50, 255),  # Green component
            random.randint(50, 255)   # Blue component
        )
        self.direction= self.__init_direction()
        #print("heading: ", self.SRID[self.DIRS[self.head]], self.DIRS[self.head])
    
    #SET FUNCTIONS
    def set_direction(self, direction):
        self.direction = direction

    #GET FUNCTIONS
    def get_right_turn(self):
        #Detta är från Charlies kod, vad är dessa wholes för något?
        wholes = [Agent.N, Agent.E, Agent.S, Agent.W]
        #quarts = [Ant.NE, Ant.SE, Ant.SW, Ant.NW]
        index = wholes.index(self.direction) + 1
        indx = index if index < len(wholes) else 0
        return wholes[indx]
    
    def get_left_turn(self):
        wholes = [Agent.N, Agent.W,Agent.S,Agent.E]
        #quarts = [Ant.NE, Ant.SE, Ant.SW, Ant.NW]
        index = wholes.index(self.direction) +1
        nidx = index if index < len(wholes) else 0
        return wholes[nidx]
    
     def get_position_of_teammates(): #PSEUDO CODE
        position = 'l'
        return position
    
        def calc_distance_to_teammate(teammate_position, self): #PSEUDO CODE
        distance = self.position - teammate_position
        return distance
    
    def monitor_distance_to_teammates(distance): #PSEUDO CODE
        max_distance = 100
        if distance > max_distance:

    #ACTION FUNCTIONS
    def turn_left(self):
        """ turns 90 degrees clock wise"""
        self.direction = self.get_left_turn()

    def turn_right(self):
        """ turns 90 degrees clock wise"""
        self.direction = self.get_right_turn()
    
    def move(self, dt):
        #Kod för att styra hur drönarnas platser uppdateras

        #keep moving in direction if still within range of 2 teammates
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            self.position.y -= 300 * dt
        if keys[pygame.K_s]:
            self.position.y += 300 * dt
        if keys[pygame.K_a]:
            self.position.x -= 300 * dt
        if keys[pygame.K_d]:
            self.position.x += 300 * dt
    
    def draw(self, screen):
        # Create a surface for the translucent circle
        circle_surface = pygame.Surface((200, 200), pygame.SRCALPHA)
        # Draw the light blue circle with transparency (fourth value is alpha, 0-255)
        pygame.draw.circle(circle_surface, (173, 216, 230, 128), (100, 100), 100)
        # Blit the translucent circle onto the screen
        screen.blit(circle_surface, (self.position.x - 100, self.position.y - 100))
        # Draw the agent's colored circle
        pygame.draw.circle(screen, self.color, self.position, 15)