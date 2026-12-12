from estructuras.lista_enlazada import ListaEnlazada
from modelo.pedido import Pedido

class Cliente:
    """Clase modelo para almacenar la informacion de los usuarios de DomiRuta"""

    def __init__(self, codigo: int, nombre: str, telefono: str, barrio: str) -> None:
        self.codigo = codigo
        self.nombre = nombre
        self.telefono = telefono
        self.barrio = barrio
        self.historial: ListaEnlazada[Pedido] = ListaEnlazada()
