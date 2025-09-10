from Nodo import Nodo

class Lista:
    def __init__(self):
        self.primero = None
        self.ultimo = None
        self.size = 0

    def agregar(self, valor):
        nuevo = Nodo(None, valor)
        if self.primero is None:
            self.primero = nuevo
            self.ultimo = nuevo
        else:
            self.ultimo.siguiente = nuevo
            self.ultimo = nuevo
    