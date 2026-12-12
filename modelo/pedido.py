from enum import Enum, auto

class EstadoPedido(Enum):
    """Representa las etapas de un pedido"""

    EN_ESPERA = auto()
    ASIGNADO = auto()
    ENTREGADO = auto()
    CANCELADO = auto()

class Pedido:
    """Clase modelo para almacenar la informacion referente a los pedidos de DomiRuta"""

    def __init__(self, id: int, codigo_cliente: int, descripcion: str, valor: float, barrio_destino: str, urgente: bool, estado: EstadoPedido):
        self.id = id
        self.codigo_cliente = codigo_cliente
        self.descripcion = descripcion 
        self.valor = valor
        self.barrio_dedstino = barrio_destino
        self.urgente = urgente
        self.estado = estado

    def __str__(self):
        urgencia = "normal"
        
        if self.urgente:
            urgencia = "urgente"

        return f"{self.id}. {self.descripcion} | {self.barrio_dedstino} | {self.valor:.2f} | {urgencia} | {self.estado.name}" 
        

