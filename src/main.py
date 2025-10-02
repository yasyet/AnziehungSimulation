# Classes
from classes.body import Body

# Libraries
import pygame
import math

def main():
    # Simulation parameters
    gravity = 0.1  # Gravitational constant
    screen_size = (1500, 1000)
    screen_center = (screen_size[0] // 2, screen_size[1] // 2)

    # Initialize Pygame
    pygame.init()
    screen = pygame.display.set_mode(screen_size)
    pygame.display.set_caption("Particle Simulation")
    clock = pygame.time.Clock()

    # Create a Body instance
    bodies = [Body(position=(screen_center[0], screen_center[1] + 300), vx=0, vy=0, mass=10000, radius=50, color=(143, 0, 133)),
              Body(position=(screen_center[0], screen_center[1]), vx=0, vy=0, mass=100, radius=25, color=(0, 143, 133)),
              Body(position=(screen_center[0], screen_center[1] + 150), vx=0, vy=-0, mass=10, radius=10, color=(255, 255, 255))]

    # Main loop
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill((5, 5, 20))

        # Update (gravitational forces will be calculated automatically)
        for body in bodies:
            body.update(screen, gravity, bodies)

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()

if __name__ == "__main__":
    main()