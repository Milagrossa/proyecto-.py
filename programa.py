import os
import pickle

global ALComidas
global ALPesos

#___________________________________________________________________________
def Main():
    AFComidas = "E:\\PROGRAMA.PY\\Comidas.dat"
    AFPesos = "E:\\PROGRAMA.PY\\Pesos.dat"
    if not os.path.exists(AFComidas):
        ALComidas = open(AFComidas, "w + b")
    else:
        ALComidas = open(AFComidas, "r + b")

    if not os.path.exists(AFPesos):
        ALPesos = open(AFPesos, "w + b")
    else:
        ALPesos = open(AFPesos, "r + b")
#___________________________________________________________________________
def Cierre():
    ALComidas.close()
#___________________________________________________________________________
class Comidas():
    def __init__ (self):
        self.nombre = " "
        self.calorias = 0.00

class Pesos():
    def __init__(self):
        self.peso = 0.00

regCO = Comidas()
regPE = Pesos()
#___________________________________________________________________________
def limpiar():
    if os.name == "posix":
        os.system ("clear")
    elif os.name == "ce" or os.name == "nt" or os.name == "dos":
        os.system ("cls")
#___________________________________________________________________________




def IngresoComidas():

def IngresoPeso():

def Listados():
#___________________________________________________________________________
def Menu():
    print("::::::::::::Bienvenido"::::::::::::)
    print("Ingreso de comidas")
    print("Ingreso de pesos")
    print("Listados")
    print("Modoficiar ingresos")
    opc = int(input("Qué opción elige? (0 para salir):"))

    while (opc != 0):
        if (opc == 1):
            IngresoComidas()
        elif (opc == 2):
            IngresoPeso()
        elif (opc == 3):
            Listados()
        elif (opc == 0):
            Cierre()
        
        opc = int(input("Qué opción elige? (0 para salir):"))
#___________________________________________________________________________
Menu()