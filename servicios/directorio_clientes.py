from typing import Iterator

from estructuras.arbol_bst import ArbolBST
from modelo.cliente import Cliente

class DirectorioClientes:
    """Organiza los clientes por código para generar reportes."""

    def __init__(self) -> None:
        self._arbol: ArbolBST[Cliente] = ArbolBST()

    def insertar(self, cliente: Cliente) -> None:
        """Agrega un cliente al directorio ordenado."""
        self._arbol.insertar(cliente)

    def clientes_ordenados(self) -> Iterator[Cliente]:
        """Retorna los clientes en orden ascendente de código."""
        return self._arbol.inorden()

    def clientes_en_rango(self, inicio: int, fin: int) -> Iterator[Cliente]:
        """Retorna los clientes cuyos códigos están entre los límites indicados."""
        if inicio > fin:
            raise ValueError("El código inicial no puede ser mayor que el final.")
        
        minimo = Cliente(inicio, "", "", "")
        maximo = Cliente(fin, "", "", "")
        
        return self._arbol.en_rango(minimo, maximo)
