class Pedido:
    """Clase modelo para almacenar la informacion referente a los pedidos de DomiRuta"""


    def __init__(self, id, codigo_cliente, descripcion, valor, barrio_destino, urgente, estado):
        self.id = id
        self.codigo_cliente = codigo_cliente
        self.descripcion = descripcion 
        self.valor = valor
        self.barrio_dedstino = barrio_destino
        self.urgente = urgente
        self.estado = estado 
        

