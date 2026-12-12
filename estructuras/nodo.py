from __future__ import annotations
from typing import Generic, TypeVar

T = TypeVar("T")
class Nodo(Generic[T]):
    """Almacena los valores que se utiliaran en las estructuras"""

    def __init__(self, dato: T) -> None:
        self._dato = dato
        self._siguiente: Nodo[T] | None = None 

    def obtener_dato(self) -> T:
        """Metodo publico que permite obtener el valor almacenado en el nodo"""
        return self._dato

    def obtener_siguiente(self) -> Nodo[T] | None:
        """Metodo publico que permite obtener el siguiente nodo"""
        return self._siguiengte

    def insertar_siguiente(self, siguiente: Nodo[T] | None) -> None:
        """Metodo publico que permite asignar un nodo al siguiente"""
        self._siguiente = siguiente 