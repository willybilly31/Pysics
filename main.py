import pygame
import pymunk
import pymunk.pygame_util

pygame.init()
FPS = 60

def create_water(x, y):
    water_body = pymunk.Body(mass=0.1, moment=pymunk.moment_for_circle(0.1, 0, 5))
    water_body.position = (x, y)
    water_shape = pymunk.Circle(water_body, radius=2)
    water_shape.elasticity = 0.3
    water_shape.friction = 0.5
    water_shape.color = (0, 162, 232, 40) 
    space.add(water_body, water_shape)
    return water_shape

def create_sand(x, y):
    sand_body = pymunk.Body(mass=0.1, moment=pymunk.moment_for_circle(0.1, 0, 5))
    sand_body.position = (x, y)
    sand_shape = pymunk.Poly.create_box(sand_body, (5, 5))
    sand_shape.elasticity = 0.3
    sand_shape.friction = 0.5
    sand_shape.color = (199, 172, 117, 255) 
    space.add(sand_body, sand_shape)
    return sand_shape

def explosion(space, exploison_pos, explosion_radius, explosion_force):
    hits = space.point_query(exploison_pos, explosion_radius, pymunk.ShapeFilter())
    for hit in hits:
        body = hit.shape.body
        if body.body_type == pymunk.Body.DYNAMIC:
            direction = body.position - exploison_pos
            distance = direction.length
            if distance < explosion_radius:
                force_magnitude = explosion_force * (1 - (distance / explosion_radius))
                force_vector = direction.normalized() * force_magnitude
                body.apply_impulse_at_local_point(force_vector, (0, 0))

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

def create_line(start_pos, end_pos):
    line_body = pymunk.Body(body_type=pymunk.Body.STATIC)
    line_shape = pymunk.Segment(line_body, start_pos, end_pos, 5)
    line_shape.elasticity = 0.8
    line_shape.friction = 0.5
    line_shape.color = (149, 165, 166, 255) 
    space.add(line_body, line_shape)
    return line_shape

def clear_objects():
    for ball in balls:
        space.remove(ball.body, ball)
    for box in boxes:
        space.remove(box.body, box)
    for line in lines:
        space.remove(line.body, line)
    for sand in sands:
        space.remove(sand.body, sand)
    for water in waters:
        space.remove(water.body, water)
    balls.clear()
    boxes.clear()
    lines.clear()
    sands.clear()
    waters.clear()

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
draw_options.flags = pymunk.SpaceDebugDrawOptions.DRAW_SHAPES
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

#mouse
mouse_body = pymunk.Body(body_type=pymunk.Body.KINEMATIC)
space.add(mouse_body)

balls = []
boxes = []
lines = []
sands = []
waters = []
line_start = None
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
            elif event.key == pygame.K_3:
                selected_object = "line"
            elif event.key == pygame.K_4:
                selected_object = "sand"
            elif event.key == pygame.K_5:
                selected_object = "water"
            elif event.key == pygame.K_6:
                selected_object = "explosion"

            elif event.key == pygame.K_SPACE:
                paused = not paused
            elif event.key == pygame.K_r:
                if drag_joint is not None:
                    space.remove(drag_joint)
                    drag_joint = None
                clear_objects()
                line_start = None

            elif event.key == pygame.K_UP:
                space.gravity = (0, -900)
            elif event.key == pygame.K_LEFT:
                space.gravity = (-900, 0)
            elif event.key == pygame.K_RIGHT:
                space.gravity = (900, 0)
            elif event.key == pygame.K_DOWN:
                if space.gravity == (0, 900):
                    space.gravity = (0, 0)
                else:
                    space.gravity = (0, 900)

        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                if selected_object == "ball":
                    balls.append(create_ball(event.pos[0], event.pos[1]))
                elif selected_object == "box":
                    boxes.append(create_box(event.pos[0], event.pos[1]))
                elif selected_object == "line":
                    if line_start is None:
                        line_start = event.pos
                    else:
                        lines.append(create_line(line_start, event.pos))
                        line_start = None
                elif selected_object == "explosion":
                    explosion(space, event.pos, 100, 100)

        if selected_object == "sand":
            if pygame.mouse.get_pressed()[0]:
                for i in range(5):  # Create multiple sand particles for a denser effect
                    sands.append(create_sand(*mouse_pos))
        if selected_object == "water":
            if pygame.mouse.get_pressed()[0]:
                for i in range(10):  # Create multiple water particles for a denser effect
                    waters.append(create_water(*mouse_pos)) 

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 3:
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
    if not paused:
        space.step(1 / FPS)

    for ball in balls:
        pygame.draw.circle(screen, ball.color, ball.body.position, ball.radius)
    space.debug_draw(draw_options)

    if selected_object == "line" and line_start is not None:
        pygame.draw.line(screen, (149, 165, 166), line_start, mouse_pos, 10)

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()