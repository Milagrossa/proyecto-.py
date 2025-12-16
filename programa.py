import os
import pickle
from datetime import date

ALComidas = None
ALPesos = None

 
#................APERTURA.................
def Main():
    global ALComidas, ALPesos
    AFComidas = "E:\\PROGRAMA.PY\\Comidas.dat"
    AFPesos = "E:\\PROGRAMA.PY\\Pesos.dat"
    if not os.path.exists(AFComidas):
        ALComidas = open(AFComidas, "w+b")
    else:
        ALComidas = open(AFComidas, "r+b")

    if not os.path.exists(AFPesos):
        ALPesos = open(AFPesos, "w+b")
    else:
        ALPesos = open(AFPesos, "r+b")

Main()


def Cierre():
    global ALComidas, ALPesos
    ALComidas.close()
    ALPesos.close()
 
class Comidas():
    def __init__ (self):
        self.nombre = " "
        self.calorias = 0.00

class Pesos():
    def __init__(self):
        self.peso = 0.00

Rcomidas = Comidas()
Rpesos = Pesos()
 
def limpiar():
    if os.name == "posix":
        os.system ("clear")
    elif os.name == "ce" or os.name == "nt" or os.name == "dos":
        os.system ("cls")
 
def hoy_str():
    return date.today().isoformat()


def IngresoComidas():
    global ALComidas
    Rcomidas = Comidas()
    Rcomidas.nombre = input("Ingresá nombre de la comida: ")
    Rcomidas.calorias = input("Ingresá el número de calorías: ")
    print()
    respuesta = input("Querés añadir otra comida)? (S/N): ")
    if (respuesta == "S"):
        limpiar() 
        IngresoComidas()
    elif (respuesta == "N"):
        pickle.dump(Rcomidas, ALComidas)
        ALComidas.flush()
        limpiar()
        return Menu()


def IngresoPeso():
    global ALPesos
    Rpesos = Pesos()
    Rpesos.peso = input("Ingresá tu tu peso del día de hoy: ")
    pickle.dump(Rpesos, ALPesos)
    ALPesos.flush()
    limpiar()
    return Menu()

def ListadoDIA():
    pass

def ListadoSEMANA():
    pass

def ListadoMENSUAL():
    pass

def Listados():
    global ALComidas, ALPesos
    print("Listado del día")
    print("Listado de la semana")
    print("Listado del mes")
    opcion = int(input("Seleccionar (0 para volver): "))
    limpiar()

    while (opcion != 0):
        if(opcion == 1):
            ListadoDIA()
        elif(opcion == 2):
            ListadoSEMANA()
        elif(opcion == 3):
            ListadoMENSUAL()
        elif(opcion == 0):
            pantalla()
            return Menu()

def pantalla():
    print("::::::::::::Bienvenido::::::::::::")
    print("Ingreso de comidas")
    print("Ingreso de pesos")
    print("Listados")
    print("Modoficiar ingresos")

def Menu():
    global ALComidas, ALPesos
    pantalla()
    opc = int(input("Qué opción elegis? (0 para salir):"))

    while (opc != 0):
        if (opc == 1):
            limpiar()
            IngresoComidas()
        elif (opc == 2):
            limpiar()
            IngresoPeso()
        elif (opc == 3):
            limpiar()
            Listados()
        elif (opc == 0):
            limpiar()
            Cierre()
        
        opc = int(input("Qué opción elige? (0 para salir):"))

Menu()