
### Alumno: Raul Ruiz Griego
###
###
from p5 import *
from classes.clases import *
from models.models import Ventana

MAX_WIDTH = 800
MAX_HEIGHT = 700
ventana1 = None
# 1.0 -> tamaño real (igual que la clase anterior)
# 2.0 -> el doble de tamaño
# 0.5 -> la mitad de tamaño
ESCALA_PRUEBA = 0.5

def setup():
    global ventana1
    size(MAX_WIDTH, MAX_HEIGHT)
    ventana1 = Ventana(escala=ESCALA_PRUEBA)


def draw():
    background(220)
    ventana1.dibujar()

run()