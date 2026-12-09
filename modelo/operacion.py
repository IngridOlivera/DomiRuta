class Operacion:
    """Clase modelo para registrar la operacion efectuada sobre un pedido de DomiRuta"""

    def __init__ (self, tipo, dato_afectado, estado_anterior):
        self.tipo = tipo
        self.dato_afectado = dato_afectado
        self.estaddo_anterior = estado_anterior
