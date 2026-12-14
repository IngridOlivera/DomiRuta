from estructuras.nodo import Nodo
from typing import Generic, TypeVar

T = TypeVar("T")

class Cola(Generic[T]):
    """Estructura que permite atender nodos en orden de llegada."""

    def __init__(self) -> None:
        self._nodo: Nodo[T] | None = None
        self._tamano: int = 0

    def encolar(self, nodo: Nodo[T]) -> None:
        """Añade un nuevo nodo a la cola."""
        if self._nodo is None:
            self._nodo = nodo
        else:
            actual = self._nodo
            siguiente = actual.obtener_siguiente()

            while siguiente is not None:
                actual = siguiente
                siguiente = siguiente.obtener_siguiente()

            actual.insertar_siguiente(nodo)

        self._tamano += 1

    def desencolar(self) -> Nodo[T] | None:
        """Retira y retorna el primer nodo, o None si la cola está vacía."""
        if self._nodo is None:
            return

        atendido = self._nodo
        self._nodo = atendido.obtener_siguiente()
        atendido.insertar_siguiente(None)

        self._tamano -= 1
        return atendido

    def frente(self) -> Nodo[T] | None:
        """Retorna el nodo que está al frente de la cola"""
        return self._nodo

    def esta_vacia(self) -> bool:
        """Retorna true si la cola está vacia o false si no."""
        return self._nodo is None

    def mostrar_nodos(self) -> None:
        """Imprime los datos de los nodos en orden de llegada."""
        nodo = self._nodo

        while nodo is not None:
            print(nodo.obtener_dato())
            nodo = nodo.obtener_siguiente()

    def __len__(self) -> int:
        """Retorna la cantidad de nodos de la cola."""
        return self._tamano
