
import pygame
from pygame.locals import *

from OpenGL.GL import *
from OpenGL.GLU import *



# Cube Data


vertices = (
    (1, -1, -1),
    (1, 1, -1),
    (-1, 1, -1),
    (-1, -1, -1),
    (1, -1, 1),
    (1, 1, 1),
    (-1, -1, 1),
    (-1, 1, 1)
)

surfaces = (
    (0,1,2,3),
    (3,2,7,6),
    (6,7,5,4),
    (4,5,1,0),
    (1,5,7,2),
    (4,0,3,6)
)

edges = (
    (0,1),
    (1,2),
    (2,3),
    (3,0),
    (4,5),
    (5,7),
    (7,6),
    (6,4),
    (0,4),
    (1,5),
    (2,7),
    (3,6)
)

# RGBA Colors (A = transparency)
colors = (
    (1,0,0,0.6),
    (0,1,0,0.6),
    (0,0,1,0.6),
    (1,1,0,0.6),
    (1,0,1,0.6),
    (0,1,1,0.6)
)

# Surface normals for lighting
normals = (
    (0, 0, -1),
    (0, 0, 1),
    (0, -1, 0),
    (0, 1, 0),
    (-1, 0, 0),
    (1, 0, 0)
)



# Draw Cube


def draw_cube():

    # Draw faces
    glBegin(GL_QUADS)

    for i, surface in enumerate(surfaces):

        glColor4fv(colors[i])

        glNormal3fv(normals[i])

        for vertex in surface:
            glVertex3fv(vertices[vertex])

    glEnd()

    # Draw edges
    glDisable(GL_LIGHTING)

    glColor3f(1,1,1)

    glBegin(GL_LINES)

    for edge in edges:
        for vertex in edge:
            glVertex3fv(vertices[vertex])

    glEnd()

    glEnable(GL_LIGHTING)



# Initialize Pygame

pygame.init()

display = (1000, 700)

pygame.display.set_mode(display, DOUBLEBUF | OPENGL)

pygame.display.set_caption("Advanced OpenGL Cube Project")

clock = pygame.time.Clock()



# OpenGL Settings


# Depth
glEnable(GL_DEPTH_TEST)

# BLENDING 
glEnable(GL_BLEND)
glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)

#  SHADING 
glShadeModel(GL_SMOOTH)

# LIGHTING 
glEnable(GL_LIGHTING)
glEnable(GL_LIGHT0)

light_position = (4, 4, 4, 1)
light_diffuse = (1, 1, 1, 1)

glLightfv(GL_LIGHT0, GL_POSITION, light_position)
glLightfv(GL_LIGHT0, GL_DIFFUSE, light_diffuse)

#  FOG 
glEnable(GL_FOG)

fog_color = (0.1, 0.1, 0.1, 1)

glFogfv(GL_FOG_COLOR, fog_color)
glFogf(GL_FOG_DENSITY, 0.05)
glFogi(GL_FOG_MODE, GL_EXP2)

# Background color
glClearColor(0.1, 0.1, 0.1, 1)

# PROJECTION 
glMatrixMode(GL_PROJECTION)

gluPerspective(45, display[0] / display[1], 0.1, 50.0)

glMatrixMode(GL_MODELVIEW)



# Rotation Variables


rotation_x = 0
rotation_y = 0

speed_x = 1
speed_y = 1



# Main Loop


running = True

while running:

    for event in pygame.event.get():

        # Quit
        if event.type == pygame.QUIT:
            running = False

        # Mouse controls
        if event.type == pygame.MOUSEBUTTONDOWN:

            # Left click = faster
            if event.button == 1:
                speed_x += 0.5
                speed_y += 0.5

            # Right click = reverse
            elif event.button == 3:
                speed_x *= -1
                speed_y *= -1

            # Middle click = reset
            elif event.button == 2:
                speed_x = 1
                speed_y = 1

    # Update rotation
    rotation_x += speed_x
    rotation_y += speed_y

    # Clear screen
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

    # Reset matrix
    glLoadIdentity()

    # Move cube away
    glTranslatef(0.0, 0.0, -7)

    # Rotate cube
    glRotatef(rotation_x, 1, 0, 0)
    glRotatef(rotation_y, 0, 1, 0)

    # Draw cube
    draw_cube()

    # Update display
    pygame.display.flip()

    # FPS
    clock.tick(60)

pygame.quit()