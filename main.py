import pygame
import pymunk
import pymunk.pygame_util
from pygame._sdl2.video import Window


pygame.init()

FPS = 60


def create_ball(x, y):
    ball_body = pymunk.Body(mass=1, moment=pymunk.moment_for_circle(1, 0, 25))
    ball_body.position = (x, y)
    ball_shape = pymunk.Circle(ball_body, radius=25)
    ball_shape.elasticity = 0.8
    ball_shape.friction = 0.5
    ball_shape.color = (42, 110, 184, 255)
    space.add(ball_body, ball_shape)
    return ball_shape


def create_box(x, y):
    box_body = pymunk.Body(mass=1, moment=pymunk.moment_for_box(1, (50, 50)))
    box_body.position = (x, y)
    box_shape = pymunk.Poly.create_box(box_body, (50, 50))
    box_shape.elasticity = 0.8
    box_shape.friction = 0.5
    box_shape.color = (42, 110, 184, 255) 
    space.add(box_body, box_shape)
    return box_shape

def clear_objects():
    for ball in balls:
        space.remove(ball.body, ball)
    for box in boxes:
        space.remove(box.body, box)

    balls.clear()
    boxes.clear()

def switch_object():
     if event.type == pygame.KEYDOWN:
          if event.key == pygame.K_1:
               if event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1:
                         create_ball(event.pos[0], event.pos[1])
     elif event.key == pygame.K_2:
          if event.type == pygame.MOUSEBUTTONDOWN:
               if event.button == 3:
                    create_box(event.pos[0], event.pos[1])
    
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("PySics")
clock = pygame.time.Clock()
background = (35, 49, 64)

space = pymunk.Space()
space.gravity = (0, 900)
draw_options = pymunk.pygame_util.DrawOptions(screen)

#floor
floor_shape = pymunk.Segment(space.static_body, (0, 606), (800, 606), 5)
floor_shape.friction = 1.0
floor_shape.elasticity = 0.9
space.add(floor_shape)

#left wall
left_wall_shape = pymunk.Segment(space.static_body, (-6, 0), (-6, 600), 5)
left_wall_shape.friction = 1.0
left_wall_shape.elasticity = 0.9
space.add(left_wall_shape)

#right wall
right_wall_shape = pymunk.Segment(space.static_body, (805, 0), (805, 600), 5)
right_wall_shape.friction = 1.0
right_wall_shape.elasticity = 0.9
space.add(right_wall_shape)

#roof
roof_shape = pymunk.Segment(space.static_body, (0, -6), (800, -6), 5)
roof_shape.friction = 1.0
roof_shape.elasticity = 0.9
space.add(roof_shape)

#slant
slant_shape = pymunk.Segment(space.static_body, (399, 300), (600, 450), 5)
slant_shape.friction = 1.0
slant_shape.elasticity = 1.2
space.add(slant_shape)

#mouse
mouse_body = pymunk.Body(body_type=pymunk.Body.KINEMATIC)
space.add(mouse_body)

# Window inertia
window = Window.from_display_module()
previous_window_pos = pymunk.Vec2d(*window.position)
previous_window_velocity = pymunk.Vec2d(0, 0)

inertia_strength = 0.5
inertia_smoothing = 0.1
max_window_speed = 1500




balls = []
boxes = []
running = True
selected_object = "ball"  # Default object is ball
drag_joint = None  # Initialize drag_joint to None

paused = False
running = True

while running:
    mouse_pos = pygame.mouse.get_pos()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
             if event.key == pygame.K_1:
                  selected_object = "ball"
             elif event.key == pygame.K_2:
                  selected_object = "box"

        if event.type == pygame.MOUSEBUTTONDOWN:
             if event.button == 1: 
                  if selected_object == "ball":
                       balls.append(create_ball(event.pos[0], event.pos[1]))
                  elif selected_object == "box":
                       boxes.append(create_box(event.pos[0], event.pos[1]))

        if event.type == pygame.KEYDOWN:
                 if event.key == pygame.K_r:
                      if drag_joint is not None:
                            space.remove(drag_joint)
                            drag_joint = None
                      clear_objects()    

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                paused = not paused

        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 3:
            # point_query_nearest checks for shapes within a radius (5px) of the cursor
            hit = space.point_query_nearest(mouse_pos, 5, pymunk.ShapeFilter())
            if hit and hit.shape.body.body_type == pymunk.Body.DYNAMIC:
                mouse_body.position = mouse_pos
                # Connect mouse_body to the exact point clicked on the shape
                drag_joint = pymunk.PivotJoint(mouse_body, hit.shape.body, mouse_pos)
                drag_joint.max_force = 50000  # Limits pull strength so it feels natural
                drag_joint.error_bias = (1 - 0.15) ** 60  # Smooths out springiness
                space.add(drag_joint)

        elif event.type == pygame.MOUSEBUTTONUP and event.button == 3:
            if drag_joint is not None:
                space.remove(drag_joint)
                drag_joint = None

        

    screen.fill(background) 

    mouse_body.position = mouse_pos

    # Window inertia
    window_pos = pymunk.Vec2d(*window.position)
    raw_velocity = (window_pos - previous_window_pos) * FPS

    # Limit window velocity
    if raw_velocity.length > max_window_speed:
        raw_velocity = raw_velocity.normalized() * max_window_speed

    # Smooth window movement
    window_velocity = previous_window_velocity + (
        raw_velocity - previous_window_velocity
    ) * inertia_smoothing

    velocity_change = window_velocity - previous_window_velocity

    previous_window_pos = window_pos
    previous_window_velocity = window_velocity

        


    space.step(1 / FPS)
        

    for ball in balls:
        pygame.draw.circle(screen, ball.color, ball.body.position, ball.radius)
    
    space.debug_draw(draw_options)

    

    pygame.display.flip()
    clock.tick(FPS) 

pygame.quit()