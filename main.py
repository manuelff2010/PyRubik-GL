import pygame
from pygame.locals import *
import math
import graphics
import logic
from OpenGL.GLU import *
from OpenGL.GL import *
def main():
    pygame.init()
    display = (800,600)
    pygame.display.set_mode(display, DOUBLEBUF|OPENGL)

    gluPerspective(45, (display[0]/display[1]), 0.1, 50.0)
    glTranslatef(1.3,0.0, -10)
    glEnable(GL_DEPTH_TEST)
    u = 0
    direc=(1,0,0)
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
        #glRotatef(1, 12, 12, 10)
        glClear(GL_COLOR_BUFFER_BIT|GL_DEPTH_BUFFER_BIT)
        graphics.cube_generator(u,direc,(0,0,0))

        if u < 360:
            u += 2
        else:    
            u=0
            if direc == (1,0,0):
                direc = (0,1,0)
            elif direc == (0,1,0):
                direc = (0,0,1)
            else:
                direc = (1,0,0)
        print(u)
        pygame.display.flip()
        pygame.time.wait(1)


main()