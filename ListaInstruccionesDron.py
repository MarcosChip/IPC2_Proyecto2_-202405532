from NodoPDron import nodo

class ListaInstruccionesDron:
    def __init__(self):
        self.primero = None
        self.ultimo = None
        self.size = 0

    def insertar(self, siguiente, estado, seg=0):
        nuevo = nodo(siguiente, estado, seg)
        if self.primero is None:
            self.primero = self.ultimo = nuevo
        else:
            self.ultimo.siguiente = nuevo
            self.ultimo = nuevo
        self.size += 1