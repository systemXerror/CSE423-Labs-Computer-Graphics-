from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import sys, os, random


W_Width, W_Height = 500, 800


# Margins for button placement

MARGIN = 10
btn_size = 40
btn1_x, btn1_y = MARGIN,                  W_Height - btn_size - MARGIN      # Restart 
btn2_x, btn2_y = (W_Width - btn_size)/2,  W_Height - btn_size - MARGIN      # Pause/Play
btn3_x, btn3_y = W_Width - btn_size - MARGIN, W_Height - btn_size - MARGIN   # Quit 


# Catcher “bowl”

bowl_w, bowl_h = 120, 20
bowl_x = (W_Width - bowl_w) / 2.0
bowl_y = 30.0
bowl_step = 30.0
bowl_color = (1.0, 1.0, 1.0)

# Falling diamond

dia_r = 20.0
dia_speed = 2.0

def spawn_diamond():
    global dia_x, dia_y, dia_color
    dia_x = random.uniform(dia_r, W_Width - dia_r)
    dia_y = W_Height - dia_r - 10.0
    dia_color = (
        random.uniform(0.6, 1.0),
        random.uniform(0.6, 1.0),
        random.uniform(0.6, 1.0),
    )

spawn_diamond()

# Game state

paused    = False
gameOver  = False
showPlay  = False   # False = draw , True = draw 
score     = 0

# Midpoint/Bresenham line‐drawing with GL_POINTS

def draw_line(x0, y0, x1, y1):
    dx = abs(int(x1)-int(x0))
    dy = abs(int(y1)-int(y0))
    sx = 1 if x0 < x1 else -1
    sy = 1 if y0 < y1 else -1
    err = dx - dy
    xi, yi = int(x0), int(y0)
    glBegin(GL_POINTS)
    while True:
        glVertex2i(xi, yi)
        if xi == int(x1) and yi == int(y1):
            break
        e2 = 2*err
        if e2 > -dy:
            err -= dy
            xi += sx
        if e2 < dx:
            err += dx
            yi += sy
    glEnd()

# Draw everything

def draw():
    # -- catcher bowl --
    glColor3f(*bowl_color)
    x0, y0 = bowl_x, bowl_y
    x1, y1 = bowl_x + bowl_w, bowl_y + bowl_h
    draw_line(x0, y0, x1, y0)
    draw_line(x1, y0, x1, y1)
    draw_line(x1, y1, x0, y1)
    draw_line(x0, y1, x0, y0)

    # -- diamond (only if playing or before Game Over) --
    if not gameOver:
        glColor3f(*dia_color)
        pts = [
            (dia_x,     dia_y + dia_r),
            (dia_x + dia_r, dia_y    ),
            (dia_x,     dia_y - dia_r),
            (dia_x - dia_r, dia_y    ),
        ]
        for i in range(4):
            xA, yA = pts[i]
            xB, yB = pts[(i+1) % 4]
            draw_line(xA, yA, xB, yB)

    # -- buttons --
    # 1) Teal (triangle + base line)
    glColor3f(0.0, 0.8, 0.8)
    tip_x = btn1_x
    tip_y = btn1_y + btn_size/2
    top_x = btn1_x + btn_size
    top_y = btn1_y + btn_size
    bot_x = top_x
    bot_y = btn1_y
    # base
    draw_line(top_x, top_y, bot_x, bot_y)
    # sides
    draw_line(top_x, top_y, tip_x, tip_y)
    draw_line(bot_x, bot_y, tip_x, tip_y)

    # 2) Amber play/pause
    glColor3f(0.9, 0.7, 0.0)
    if showPlay:
        #  triangle
        px, py = btn2_x+8, btn2_y+8
        draw_line(px, py, px, py+24)
        draw_line(px, py, px+24, py+12)
        draw_line(px, py+24, px+24, py+12)
    else:
        #  two skinny rectangles
        # left bar
        lx0, ly0 = btn2_x+8,  btn2_y+8
        lx1, ly1 = btn2_x+14, btn2_y+32
        draw_line(lx0, ly0, lx1, ly0)
        draw_line(lx1, ly0, lx1, ly1)
        draw_line(lx1, ly1, lx0, ly1)
        draw_line(lx0, ly1, lx0, ly0)
        # right bar
        rx0, ry0 = btn2_x+26, btn2_y+8
        rx1, ry1 = btn2_x+32, btn2_y+32
        draw_line(rx0, ry0, rx1, ry0)
        draw_line(rx1, ry0, rx1, ry1)
        draw_line(rx1, ry1, rx0, ry1)
        draw_line(rx0, ry1, rx0, ry0)

    # 3) Red 
    glColor3f(0.9, 0.2, 0.2)
    xA, yA = btn3_x+8, btn3_y+8
    xB, yB = btn3_x+32, btn3_y+32
    xC, yC = btn3_x+32, btn3_y+8
    xD, yD = btn3_x+8, btn3_y+32
    draw_line(xA, yA, xB, yB)
    draw_line(xC, yC, xD, yD)

# Advance game state

def animate():
    global dia_y, dia_speed, score, gameOver, bowl_color
    if not paused and not gameOver:
        dia_y -= dia_speed

        # catch?
        if (dia_x + dia_r >= bowl_x
            and dia_x - dia_r <= bowl_x + bowl_w
            and dia_y - dia_r <= bowl_y + bowl_h
            and dia_y + dia_r >= bowl_y):
            score += 1
            print(f"Score: {score}")
            dia_speed += 0.5
            spawn_diamond()

        # miss?
        elif dia_y + dia_r < 0:
            gameOver = True
            bowl_color = (1.0, 0.0, 0.0)
            print(f"Game Over! Final Score: {score}")

    glutPostRedisplay()

# GL setup

def iterate():
    glViewport(0, 0, W_Width, W_Height)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glOrtho(0, W_Width, 0, W_Height, -1, 1)
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

def display():
    glClear(GL_COLOR_BUFFER_BIT)
    iterate()
    draw()
    animate()
    glutSwapBuffers()

def init():
    glClearColor(0, 0, 0, 1)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(60, W_Width/W_Height, 1, 1000)

# Input

def mouseListener(button, state, x, y):
    global paused, showPlay, score, gameOver, bowl_color, dia_speed
    if button == GLUT_LEFT_BUTTON and state == GLUT_DOWN:
        my = W_Height - y

        # Restart 
        if btn1_x <= x <= btn1_x+btn_size and btn1_y <= my <= btn1_y+btn_size:
            score     = 0
            dia_speed = 2.0
            paused    = False
            gameOver  = False
            showPlay  = False
            bowl_color= (1.0, 1.0, 1.0)
            spawn_diamond()
            print("Starting Over")

        # Pause/Play
        if btn2_x <= x <= btn2_x+btn_size and btn2_y <= my <= btn2_y+btn_size:
            if not gameOver:
                paused    = not paused
                showPlay  = paused
                print("Paused" if paused else "Resumed")

        # Quit 
        if btn3_x <= x <= btn3_x+btn_size and btn3_y <= my <= btn3_y+btn_size:
            print(f"Goodbye! Final Score: {score}")
            glutDestroyWindow(glutGetWindow())
            os._exit(0)

    glutPostRedisplay()

def special_keyboard_listener(key, x, y):
    global bowl_x
    if not paused and not gameOver:
        if key == GLUT_KEY_LEFT:
            bowl_x = max(0, bowl_x - bowl_step)
        elif key == GLUT_KEY_RIGHT:
            bowl_x = min(W_Width - bowl_w, bowl_x + bowl_step)
    glutPostRedisplay()

# Main 
if __name__ == "__main__":
    glutInit()
    glutInitWindowSize(W_Width, W_Height)
    glutInitWindowPosition(100, 100)
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB)
    glutCreateWindow(b"Diamond Catch - Perfected")

    init()
    glutDisplayFunc(display)
    glutMouseFunc(mouseListener)
    glutSpecialFunc(special_keyboard_listener)
    glutMainLoop()

