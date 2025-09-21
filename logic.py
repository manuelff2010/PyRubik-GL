colors = (
    (1,0,0),
    (1,0.5,0),
    (0,0,1),
    (0,1,0),
    (1,1,1),
    (1,1,0),
    )
instrucciones = {
    "U":(0,1,0),
    "D":(0,-1,0),
    "R":(-1,0,0),
    "L":(1,0,0),
    "B":(0,0,-1),
    "F":(0,0,1)
}
class cube():
    def __init__(self,colors,point,angle):
        self.colors = colors
        self.point = point
        self.angle = angle

class logic():
    def __init__(self):
        """
        fondo    medio    inicio
        o 1 o    5 o 6    oo 9  oo
        2 o 3    o o o    10 o  11
        o 4 o    7 o 8    oo 12 oo

        1 o 2             5 o 6     
        o o o             o o o
        3 o 4             7 o 8

        o o o    o 2 o    o o o
        o 1 o    3 o 4    o 6 o
        o o o    o 5 o    o o o
        """
        #(identificador, posicion, orientacion)
        self.aristas = [(i+1, i+1, 0) for i in range(12)]
        self.esquinas = [(i+1, i+1, 0) for i in range(8)]
        print(self.aristas)
        print(self.esquinas)
        self.centros = [1,2,3,4,5,6]
        self.giro_U()

    def giro_U(self):
        cambios_esquinas = [5,1,6,2]
        cambios_aristas = [5,9,1,6]


logic()