import circleshape, constants, pygame, logger, random

class Asteroid(circleshape.CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, ("white"), self.position, self.radius, constants.LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= constants.ASTEROID_MIN_RADIUS:
            return
        else:
            logger.log_event("asteroid_split")
            split_angle = random.uniform(20, 50)
            split_velocity1 = self.velocity.rotate(split_angle)
            split_velocity2 = self.velocity.rotate(split_angle * -1)
            new_radius = self.radius - constants.ASTEROID_MIN_RADIUS
            new_asteroid1 = Asteroid(self.position[0], self.position[1], new_radius)
            new_asteroid2 = Asteroid(self.position[0], self.position[1], new_radius)
            new_asteroid1.velocity = split_velocity1 * 1.2
            new_asteroid2.velocity = split_velocity2 * 1.2
