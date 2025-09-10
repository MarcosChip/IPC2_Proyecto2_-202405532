class Nodo:
    def __init__(self, siguiente, estado, seg=0):
        self.siguiente = siguiente
        self.estado = estado
        self.seg = seg

    def estadoActual(self):
        return f"Segundo: {self.seg}, Estado: {self.estado}, Siguiente: {self.siguiente}, "