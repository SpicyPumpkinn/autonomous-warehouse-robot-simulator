import math
from turtle import distance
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

        # Store robot trajectory
        self.trajectory = [(self.x, self.y)]

        # Total distance travelled in meters
        self.total_distance = 0.0

    def update(self, v, omega, dt, world_width, world_height):

        self.v = v
        self.omega = omega

        # Store previous position
        old_x = self.x
        old_y = self.y

        # Euler integration
        self.x += v * math.cos(self.theta) * dt
        self.y += v * math.sin(self.theta) * dt
        self.theta += omega * dt

        # Normalize heading
        self.theta = (
            (self.theta + math.pi) % (2 * math.pi)
        ) - math.pi

        # Warehouse boundary constraints
        self.x = max(
            self.radius,
            min(self.x, world_width - self.radius)
        )

        self.y = max(
            self.radius,
            min(self.y, world_height - self.radius)
        )

        # Calculate displacement
        dx = self.x - old_x
        dy = self.y - old_y

        # Calculate Euclidean distance
        distance = math.sqrt(dx**2 + dy**2)

        # Accumulate total distance
        self.total_distance += distance

        # Record actual movement
        if distance > 0:
            self.trajectory.append((self.x, self.y))

    def draw(self, screen, scale):

        # Convert meters to pixels
        px = int(self.x * scale)
        py = screen.get_height() - int(self.y * scale)

        radius_px = int(self.radius * scale)

        # Draw robot trajectory
        if len(self.trajectory) > 1:

            points = [
                (
                    int(x * scale),
                    screen.get_height() - int(y * scale)
                )
                for x, y in self.trajectory
            ]

            pygame.draw.lines(
                screen,
                (0, 200, 150),
                False,
                points,
                2
            )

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