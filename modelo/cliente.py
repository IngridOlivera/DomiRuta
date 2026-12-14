from __future__ import annotations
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

    def __lt__(self, otro: Cliente) -> bool:
        """Compara clientes por su código para mantenerlos ordenados."""
        if not isinstance(otro, Cliente):
            return NotImplemented
        
        return self.codigo < otro.codigo

    def __eq__(self, otro: object) -> bool:
        """Indica si dos clientes tienen el mismo código."""
        if not isinstance(otro, Cliente):
            return NotImplemented
        
        return self.codigo == otro.codigo
