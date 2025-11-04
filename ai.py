import random
import pygame

# --- Agent class ---
class Agent:
    def __init__(self, name, x, y):
        self.name = name
        self.position = pygame.Vector2(x, y)
        # Generate a random color for this agent
        self.color = (
            random.randint(50, 255),  # Red component
            random.randint(50, 255),  # Green component
            random.randint(50, 255)   # Blue component
        )
    
    def move(self, dt):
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
        pygame.draw.circle(circle_surface, (173, 216, 230, 128), (100, 100), 50)
        # Blit the translucent circle onto the screen
        screen.blit(circle_surface, (self.position.x - 100, self.position.y - 100))
        # Draw the agent's colored circle
        pygame.draw.circle(screen, self.color, self.position, 15)

# --- World class ---
class World:
    def __init__(self, preset):
        self.preset = preset
        self.border_rect = None
        self.walls = []
        self._init_preset(preset)

    def _init_preset(self, preset):
        if preset == 'small_square':
            self.border_rect = pygame.Rect(200, 150, 400, 400)
        elif preset == 'medium_square':
            self.border_rect = pygame.Rect(100, 100, 800, 500)
        elif preset == 'large_square':
            self.border_rect = pygame.Rect(50, 50, 1100, 600)
        elif preset == 'labyrinth_small':
            self.border_rect = pygame.Rect(200, 150, 400, 400)
            self.walls = [
                pygame.Rect(400, 250, 20, 250),
                pygame.Rect(400, 250, 100, 20),
                pygame.Rect(200, 350, 200, 20)
            ]
        elif preset == 'labyrinth_medium':
            self.border_rect = pygame.Rect(100, 100, 800, 500)
            self.walls = [
                pygame.Rect(200, 100, 20, 400),
                pygame.Rect(400, 300, 400, 20),
                pygame.Rect(600, 400, 20, 300),
                pygame.Rect(300, 500, 400, 20)
            ]
        elif preset == 'labyrinth_large':
            self.border_rect = pygame.Rect(50, 50, 1100, 600)
            self.walls = [
                pygame.Rect(200, 50, 20, 500),
                pygame.Rect(400, 300, 500, 20),
                pygame.Rect(900, 100, 20, 400),
                pygame.Rect(600, 600, 400, 20),
                pygame.Rect(50, 400, 300, 20)
            ]

    def is_inside(self, pos):
        # Check if pos is inside border and not inside any wall
        if not self.border_rect.collidepoint(pos):
            return False
        for wall in self.walls:
            if wall.collidepoint(pos):
                return False
        return True

    def draw(self, screen):
        # Fill everything black
        screen.fill(BLACK)
        # Draw allowed area (white)
        pygame.draw.rect(screen, WHITE, self.border_rect)
        # Draw walls (black)
        for wall in self.walls:
            pygame.draw.rect(screen, BLACK, wall)

# --- Simulation main loop ---
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
LIGHT_BLUE = (173, 216, 230)  # Light blue color for the range circle
world_size = 100

def main():
    # Choose world preset
    presets = [
        'small_square', 'medium_square', 'large_square',
        'labyrinth_small', 'labyrinth_medium', 'labyrinth_large'
    ]
    print("Choose world preset:")
    for i, p in enumerate(presets):
        print(f"{i+1}: {p}")
    preset_idx = int(input("Enter preset number: ")) - 1
    world = World(presets[preset_idx])

    num_agents = int(input("Enter the number of agents: "))
    pygame.init()
    screen = pygame.display.set_mode((1280, 720))
    clock = pygame.time.Clock()
    running = True
    dt = 0

    agents = []
    # Place agents randomly inside allowed area
    while len(agents) < num_agents:
        x = random.randint(world.border_rect.left+50, world.border_rect.right-50)
        y = random.randint(world.border_rect.top+50, world.border_rect.bottom-50)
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
