
import math
import pygame


class Robot:

    def __init__(self, x, y, theta=0.0):

        # Robot state
        self.x = x
        self.y = y
        self.theta = theta

        # Physical dimensions in meters
        self.radius = 0.25
        self.wheel_base = 0.4

        # Velocities
        self.v = 0.0
        self.omega = 0.0

    def update(self, v, omega, dt):

        self.v = v
        self.omega = omega

        # Euler integration
        self.x += v * math.cos(self.theta) * dt
        self.y += v * math.sin(self.theta) * dt
        self.theta += omega * dt

        # Normalize heading to [-pi, pi]
        self.theta = (
            (self.theta + math.pi) % (2 * math.pi)
        ) - math.pi

    def draw(self, screen, scale):

        # Convert meters to pixels
        px = int(self.x * scale)
        py = screen.get_height() - int(self.y * scale)

        radius_px = int(self.radius * scale)

        # Robot body
        pygame.draw.circle(
            screen,
            (50, 130, 240),
            (px, py),
            radius_px
        )

        # Heading indicator
        end_x = px + radius_px * math.cos(self.theta)
        end_y = py - radius_px * math.sin(self.theta)

        pygame.draw.line(
            screen,
            (255, 220, 50),
            (px, py),
            (int(end_x), int(end_y)),
            3
        )
