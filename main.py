
import pygame
import math

from robot import Robot

pygame.init()

# Simulation settings
WIDTH = 1000
HEIGHT = 700
SCALE = 100
FPS = 60

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Autonomous Warehouse Robot v0.2")

clock = pygame.time.Clock()
font = pygame.font.SysFont("consolas", 20)

# Create robot at the center
robot = Robot(x=5.0, y=3.5, theta=0.0)

MAX_SPEED = 1.0
MAX_ANGULAR_SPEED = 1.5


def draw_grid():

    for x in range(0, WIDTH, 50):
        pygame.draw.line(
            screen, (40, 50, 60),
            (x, 0), (x, HEIGHT)
        )

    for y in range(0, HEIGHT, 50):
        pygame.draw.line(
            screen, (40, 50, 60),
            (0, y), (WIDTH, y)
        )


running = True

while running:

    # Time elapsed since previous frame
    dt = clock.tick(FPS) / 1000.0

    # Process events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                robot = Robot(5.0, 3.5, 0.0)

    # Read keyboard commands
    keys = pygame.key.get_pressed()

    v = 0.0
    omega = 0.0

    if keys[pygame.K_w] or keys[pygame.K_UP]:
        v += MAX_SPEED

    if keys[pygame.K_s] or keys[pygame.K_DOWN]:
        v -= MAX_SPEED

    if keys[pygame.K_a] or keys[pygame.K_LEFT]:
        omega += MAX_ANGULAR_SPEED

    if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
        omega -= MAX_ANGULAR_SPEED

    # Update the robot state
    robot.update(
        v,
        omega,
        dt,
        WIDTH / SCALE,
        HEIGHT / SCALE
    )

    # Draw the environment
    screen.fill((25, 30, 40))

    draw_grid()

    # Draw warehouse boundaries
    pygame.draw.rect(
        screen,
        (180, 190, 210),
        (0, 0, WIDTH, HEIGHT),
        4
    )

    # Draw the robot
    robot.draw(screen, SCALE)

    # Display robot information
    information = [
        f"X: {robot.x:.2f} m",
        f"Y: {robot.y:.2f} m",
        f"Heading: {math.degrees(robot.theta):.1f} deg",
        f"Linear velocity: {robot.v:.2f} m/s",
        f"Angular velocity: {robot.omega:.2f} rad/s",
        f"Distance travelled: {robot.total_distance:.2f} m",
        "WASD: Move | R: Reset"
    ]

    for i, line in enumerate(information):

        text = font.render(
            line, True, (230, 230, 230)
        )

        screen.blit(text, (15, 15 + i * 27))

    pygame.display.flip()

pygame.quit()
