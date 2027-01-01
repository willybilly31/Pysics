import pygame
import pymunk
import pymunk.pygame_util

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("My Game")
clock = pygame.time.Clock()
background = (35, 49, 64)

space = pymunk.Space()
space.gravity = (0, 900)
draw_options = pymunk.pygame_util.DrawOptions(screen)

#floor
floor_shape = pymunk.Segment(space.static_body, (0, 606), (800, 606), 5)
floor_shape.friction = 1.0
floor_shape.elasticity = 1.2
space.add(floor_shape)

#left wall
left_wall_shape = pymunk.Segment(space.static_body, (-6, 0), (-6, 600), 5)
left_wall_shape.friction = 1.0
left_wall_shape.elasticity = 1.2
space.add(left_wall_shape)

#right wall
right_wall_shape = pymunk.Segment(space.static_body, (805, 0), (805, 600), 5)
right_wall_shape.friction = 1.0
right_wall_shape.elasticity = 1.2
space.add(right_wall_shape)

#roof
roof_shape = pymunk.Segment(space.static_body, (0, -6), (800, -6), 5)
roof_shape.friction = 1.0
roof_shape.elasticity = 1.2
space.add(roof_shape)

#slant
slant_shape = pymunk.Segment(space.static_body, (399, 300), (600, 450), 5)
slant_shape.friction = 1.0
slant_shape.elasticity = 1.2
space.add(slant_shape)

#ball
ball_body = pymunk.Body(mass=1, moment=pymunk.moment_for_circle(1, 0, 25))
ball_body.position = (400, 100)
ball_shape = pymunk.Circle(ball_body, radius=25)
ball_shape.elasticity = 0.85
ball_shape.friction = 0.5
ball_shape.color = (42, 110, 184, 255)
space.add(ball_body, ball_shape)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(background) 

    space.step(1/60.0)

    space.debug_draw(draw_options)

    pygame.display.flip()
    clock.tick(240) 

pygame.quit()