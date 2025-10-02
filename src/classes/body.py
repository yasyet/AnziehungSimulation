
import pygame
import math

class Body:
    def __init__(self, position, vx, vy, mass, radius, color=(255, 255, 255)):
        self.position = position
        self.vx = vx
        self.vy = vy
        self.mass = mass
        self.radius = radius
        self.color = color
        
    def add_force(self, fx, fy, scalar=1):
        # F = ma, so a = F/m
        # Then v = v + a * dt
        ax = fx / self.mass
        ay = fy / self.mass
        self.vx += ax * scalar
        self.vy += ay * scalar

    def set_force(self, fx, fy, scalar=1):
        # F = ma, so a = F/m
        # Then v = v + a * dt
        ax = fx / self.mass
        ay = fy / self.mass
        self.vx = ax * scalar
        self.vy = ay * scalar

    def calculate_gravitational_force(self, gravity, bodies, dt=1/60):
        # Define gravity if not given
        if gravity == None:
            gravity = 6.674e-11

        for body in bodies:
            if body == self:
                continue
            
            # Calculate distance vector
            dx = body.position[0] - self.position[0]
            dy = body.position[1] - self.position[1]
            
            # Calculate total distance
            distance = math.sqrt(dx*dx + dy*dy)
            
            # Avoid division by zero
            if distance < 1e-6:
                continue
            
            # Calculate force magnitude: F = G * m1 * m2 / r²
            force_magnitude = gravity * self.mass * body.mass / (distance * distance)
            
            # Calculate unit vector (direction from self to other body)
            unit_x = dx / distance
            unit_y = dy / distance
            
            # Calculate force components acting on SELF (not on the other body!)
            force_x = force_magnitude * unit_x
            force_y = force_magnitude * unit_y
            
            # Apply force to SELF
            self.add_force(force_x, force_y, scalar=dt)

    def showMass(self, screen):
        font = pygame.font.Font(None, round(self.radius * 1.2))
        text = font.render(str(self.mass), True, (255, 255, 255))
        text_rect = text.get_rect(center=(int(self.position[0]), int(self.position[1])))
        screen.blit(text, text_rect)

    def showVelocity(self, screen, scale=50):
        """Draw the velocity vector of the particle on the given Pygame screen."""
        # Only draw if there's actually some velocity
        if abs(self.vx) < 0.001 and abs(self.vy) < 0.001:
            return
            
        start_pos = (int(self.position[0]), int(self.position[1]))
        end_pos = (int(self.position[0] + self.vx * scale), int(self.position[1] + self.vy * scale))
        
        # Make sure the line is visible
        if abs(end_pos[0] - start_pos[0]) > 1 or abs(end_pos[1] - start_pos[1]) > 1:
            pygame.draw.line(screen, (0, 255, 0), start_pos, end_pos, 3)
            
            # Draw arrowhead
            angle = math.atan2(self.vy, self.vx)
            arrow_size = 8
            left_wing = (end_pos[0] - arrow_size * math.cos(angle - math.pi / 6),
                         end_pos[1] - arrow_size * math.sin(angle - math.pi / 6))
            right_wing = (end_pos[0] - arrow_size * math.cos(angle + math.pi / 6),
                          end_pos[1] - arrow_size * math.sin(angle + math.pi / 6))
            pygame.draw.polygon(screen, (0, 255, 0), [end_pos, left_wing, right_wing])

    def draw(self, screen, show_mass=True, show_velocity=True):
        pygame.draw.circle(screen, self.color, (int(self.position[0]), int(self.position[1])), self.radius)

        if show_mass:
            self.showMass(screen)
        if show_velocity:
            self.showVelocity(screen)

    def update(self, screen, gravity, bodies):
        self.position = (self.position[0] + self.vx, self.position[1] + self.vy)
        self.draw(screen)
        self.calculate_gravitational_force(gravity, bodies)
