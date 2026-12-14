from modelo.operacion import Operacion
from estructuras.nodo import Nodo
from typing import Generic, TypeVar

T = TypeVar("T")

class Pila(Generic[T]):
    """Estructura que permite apilar nodos, para atenderlos según el último que llegó."""

    def __init__(self) -> None:
        self._operacion: Operacion | None = None
        self._cima: Nodo[T] | None = None
        self._tamano: int = 0

    def apilar(self, nodo: Nodo[T]) -> None:
        """Añade un nuevo nodo a la pila."""
        if self.esta_vacia():
            self._cima = nodo
        else:
            cima_anterior = self._cima
            nodo.insertar_siguiente(cima_anterior)
            self._cima = nodo

        self._tamano += 1

    def desapilar(self) -> Nodo[T]:
        """Retira y retorna el nodo de la cima; si está vacía, lanza IndexError."""
        if self.esta_vacia():
            raise IndexError("La pila está vacia.")

        atendido = self._cima
        self._cima = self._cima.obtener_siguiente()
        self._tamano -= 1

        return atendido


    def cima(self) -> Nodo[T] | None:
        """Retorna el nodo que está en la cima de la pila."""
        return self._cima

    def esta_vacia(self) -> bool:
        """Retorna true si la pila está vacia o false si no."""
        return self._tamano == 0

    def __len__(self) -> int:
        """Retorna la longitud de la pila."""
        return self._tamano
