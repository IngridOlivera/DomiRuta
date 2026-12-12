class Operacion:
    """Clase modelo para registrar la operacion efectuada sobre un pedido de DomiRuta"""

    def __init__ (self, tipo: str, dato_afectado, estado_anterior) -> None:
        self.tipo = tipo
        self.dato_afectado = dato_afectado
        self.estaddo_anterior = estado_anterior
