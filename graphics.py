from OpenGL.GLU import *
from OpenGL.GL import *
import math
import logic
def vertex_generator(point):
    vertex = []
    for i in range(8):
        base = list(bin(i))
        new_vertex = []
        for o in range(3):
            if base[-1*(o+1)] == "1":
                new_vertex.append(point[o]+1)
            else:
                new_vertex.append(point[o]-1)
        vertex.append(tuple(new_vertex))
    edges = (
        (0,1),
        (1,3),
        (3,2),
        (2,0),
        (4,5),
        (5,7),
        (7,6),
        (6,4),
        (0,4),
        (1,5),
        (2,6),
        (3,7)
    )

    surfaces = (
        (0,1,3,2),
        (4,5,7,6),
        (0,1,5,4),
        (2,3,7,6),
        (0,2,6,4),
        (1,3,7,5)
    )       
    return tuple(vertex), edges, surfaces


def Rubik_generator(point):
    pass
def static_cube_generator(vertices, edges, surfaces, colors):
    glBegin(GL_QUADS)
    x = 0
    for surface in surfaces:
        glColor3fv(colors[x])
        x += 1
        for vertex in surface:
            glVertex3fv(vertices[vertex])
    glEnd()
    glBegin(GL_LINES)
    for edge in edges:
        for vertex in edge:
            glVertex3fv(vertices[vertex])
    glEnd()

def cube_generator(angulo, vector_giro, vector_cordenadas):

    glPushMatrix()  # 1. Guarda la matriz de transformación actual

    glRotatef(angulo, vector_giro[0],vector_giro[1],vector_giro[2],)

    info = vertex_generator(vector_cordenadas)
    static_cube_generator(info[0], info[1], info[2], logic.colors)
    glPopMatrix()
