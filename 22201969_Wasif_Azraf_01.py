# Task 01
# from OpenGL.GL import *
# from OpenGL.GLUT import *
# from OpenGL.GLU import *
# import random

# W_Width, W_Height = 1250, 650
# #main bg
# r, g, b = 0, 0, 0

# raindrop_count = random.randint(70, 80)
# rain_speed = 50
# rain_drops = [(random.randint(1, W_Width - 1), random.randint(50, W_Height), random.randint(20, 50)) for _ in range(raindrop_count)]
# wind_offset = 0

# house_width = 400
# house_height = 200
# center_x = W_Width / 2
# center_y = W_Height / 2

# def draw_scene():
#     #Green bg
#     glBegin(GL_TRIANGLES)
#     glColor3f(0.0, 0.4, 0.0) #
#     # First tri
#     glVertex2f(0, 0)#Bottom left
#     glVertex2f(W_Width, 0)#Bottom right
#     glVertex2f(0, W_Height / 2)#Top left
#     # Second tri
#     glVertex2f(W_Width, 0) #Bottom right
#     glVertex2f(W_Width, W_Height / 2)  #Top right
#     glVertex2f(0, W_Height / 2) #Top left
#     glEnd()
#     # Walls
#     glColor3f(1.0, 0.4, 0.4)  
#     glBegin(GL_TRIANGLES)
#     #Left wall
#     glVertex2f(center_x - house_width / 2, center_y - house_height / 2)
#     glVertex2f(center_x - house_width / 2, center_y + house_height / 2)
#     glVertex2f(center_x + house_width / 2, center_y - house_height / 2)
#     #Right wall
#     glVertex2f(center_x - house_width / 2, center_y + house_height / 2)
#     glVertex2f(center_x + house_width / 2, center_y - house_height / 2)
#     glVertex2f(center_x + house_width / 2, center_y + house_height / 2)
#     glEnd()
#     # Roof
#     glColor3f(0.5, 0.5, 1.0)  
#     glBegin(GL_TRIANGLES)
#     glVertex2f(center_x - house_width / 2 - 20, center_y + house_height / 2)
#     glVertex2f(center_x + house_width / 2 + 20, center_y + house_height / 2)
#     glVertex2f(center_x, center_y + house_height / 2 + 100)
#     glEnd()
#     # Door
#     glColor3f(0.8, 0.5, 0.2)  
#     glBegin(GL_TRIANGLES)
#     # Left triangle
#     glVertex2f(center_x - 30, center_y - house_height / 2)
#     glVertex2f(center_x - 30, center_y)
#     glVertex2f(center_x + 30, center_y - house_height / 2)
#     # Right triangle
#     glVertex2f(center_x + 30, center_y - house_height / 2)
#     glVertex2f(center_x + 30, center_y)
#     glVertex2f(center_x - 30, center_y)
#     glEnd()
#     # Windows
#     glColor3f(0.0, 1.0, 1.0)  
#     # Left window
#     glBegin(GL_TRIANGLES)
#     # Left triangle
#     glVertex2f(center_x - 80, center_y)
#     glVertex2f(center_x - 80, center_y + 50)
#     glVertex2f(center_x - 30, center_y)
#     # Right triangle
#     glVertex2f(center_x - 30, center_y)
#     glVertex2f(center_x - 30, center_y + 50)
#     glVertex2f(center_x - 80, center_y + 50)
#     glEnd()
#     # Right window
#     glBegin(GL_TRIANGLES)
#     # Left triangle
#     glVertex2f(center_x + 30, center_y)
#     glVertex2f(center_x + 30, center_y + 50)
#     glVertex2f(center_x + 80, center_y)
#     # Right triangle
#     glVertex2f(center_x + 80, center_y)
#     glVertex2f(center_x + 80, center_y + 50)
#     glVertex2f(center_x + 30, center_y + 50)
#     glEnd()
#     # Raindrops
#     global rain_drops, wind_offset
#     glColor3f(0.5, 0.6, 1.0)  #Light Blue
#     glBegin(GL_LINES)
#     for drop in rain_drops:
#         x, y, length = drop
#         glVertex2f(x, y)
#         glVertex2f(x + wind_offset, y - length)
#     glEnd()

# def _update_rain_():
#     for i in range(len(rain_drops)):
#         x, y, length = rain_drops[i]
#         y -= 1
#         if y < 0 or x < 0 or x > W_Width:
#             x = random.randint(10, W_Width - 10)
#             y = random.randint(W_Height, W_Height + 100)
#             length = random.randint(20, 50)
#         rain_drops[i] = (x, y, length)
#     glutPostRedisplay()

# def _iterate_():
#     glViewport(0, 0, W_Width, W_Height)
#     glMatrixMode(GL_PROJECTION)
#     glLoadIdentity()
#     glOrtho(0, W_Width, 0, W_Height, -1, 1)
#     glMatrixMode(GL_MODELVIEW)
#     glLoadIdentity()


# def _keyboard_listener_(key, x, y):
#     global r, g, b
#     key = key.decode('utf-8')  

#     if key == 'd':  # Day Mode
#         r, g, b = [min(c + 0.2, 1.0) for c in (r, g, b)]  # Brighten colors
#         print("Day Mode Activated")
#     elif key == 'n':  # Night Mode
#         r, g, b = [max(c - 0.2, 0.0) for c in (r, g, b)]  # Darken colors
#         print("Night Mode Activated")


# def _special_keyboard_listener_(key, x, y):
#     global wind_offset
#     # Check for left or right arrow key presses
#     if key == GLUT_KEY_LEFT and wind_offset > -10:
#         wind_offset -= 1.5  # Bend rain to the left
#         print("Rain Bending Left")
#     elif key == GLUT_KEY_RIGHT and wind_offset < 10:
#         wind_offset += 1.5  # Bend rain to the right
#         print("Rain Bending Right")
    
#     glutPostRedisplay()

# def _display_():
#     glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
#     glClearColor(r, g, b, 1.0)
#     glLoadIdentity()
#     _iterate_()
#     draw_scene()
#     glutSwapBuffers()

# def init():
#     glClearColor(0, 0, 0, 0.3)
#     glMatrixMode(GL_PROJECTION)
#     glLoadIdentity()

# glutInit()
# glutInitWindowSize(W_Width, W_Height)
# glutInitWindowPosition(0, 0)
# glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB)
# glutCreateWindow(b"House in Middle of No Where")
# init()
# glutDisplayFunc(_display_)
# glutIdleFunc(_update_rain_)
# glutSpecialFunc(_special_keyboard_listener_)
# glutKeyboardFunc(_keyboard_listener_)
# glutMainLoop()

#Task 2

from OpenGL.GL import *
from OpenGL.GLUT import *
import random
import sys

window_width, window_height = 1600, 900
POINT_RADIUS = 8
POINTS = []
pointSpeed = 0.0002
frozen = False
blinking = False

def _add_point_(x, y):
    color = (random.random(), random.random(), random.random())
    direction = (random.choice([-1, 1]), random.choice([-1, 1]))
    POINTS.append([x, y, direction[0], direction[1], color, True])

def _mouse_listener_(button, state, x, y):
    global blinking
    if button == GLUT_RIGHT_BUTTON and state == GLUT_DOWN:
        gl_x = (x / window_width - 0.5) * 2
        gl_y = (0.5 - y / window_height) * 2
        _add_point_(gl_x, gl_y)
    elif button == GLUT_LEFT_BUTTON and state == GLUT_DOWN:
        blinking = not blinking

def _special_key_listener_(key, x, y):
    global pointSpeed
    if not frozen:
        if key == GLUT_KEY_UP:
            pointSpeed *= 1.5
        elif key == GLUT_KEY_DOWN:
            pointSpeed /= 1.5

def _keyboard_listener_(key, x, y):
    global frozen
    if key == b' ':
        frozen = not frozen

def draw_points():
    glEnable(GL_POINT_SMOOTH)
    glPointSize(POINT_RADIUS)
    glBegin(GL_POINTS)
    for point in POINTS:
        if point[5]:
            glColor3f(*point[4])
            glVertex2f(point[0], point[1])
    glEnd()

def _update_points_():
    global pointSpeed
    if not frozen:
        for point in POINTS:
            point[0] += point[2] * pointSpeed
            point[1] += point[3] * pointSpeed
            if abs(point[0]) >= 1:
                point[2] *= -1
            if abs(point[1]) >= 1:
                point[3] *= -1
        if blinking:
            for point in POINTS:
                point[5] = not point[5]

def _display_():
    glClear(GL_COLOR_BUFFER_BIT)
    draw_points()
    glutSwapBuffers()
    _update_points_()
    glutPostRedisplay()

glutInit(sys.argv)
glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGBA)
glutInitWindowSize(1600, 900)
glutCreateWindow(b"Amazing Box")
glClearColor(0.0, 0.0, 0.0, 0.0)
glutInitWindowPosition(0, 0)
glOrtho(-1, 1, -1, 1, -1, 1)
glutDisplayFunc(_display_)
glutMouseFunc(_mouse_listener_)
glutSpecialFunc(_special_key_listener_)
glutKeyboardFunc(_keyboard_listener_)
glutMainLoop()

