from estructuras.cola import Cola
from estructuras.nodo import Nodo
from typing import Generic, TypeVar

T = TypeVar("T")

class ColaPrioridad(Generic[T]):
    """Estructura con dos colas para gestionar urgentes y normales por separado."""

    def __init__(self) -> None:
        self._normal: Cola[T] = Cola()
        self._urgente: Cola[T] = Cola()

    def encolar(self, nodo: Nodo[T] | None) -> None:
        """Añade un nuevo nodo a la cola correspondiente según su urgencia."""
        if nodo is None:
            return
        
        if nodo.obtener_dato().urgente:
            self._urgente.encolar(nodo)
        else:
            self._normal.encolar(nodo)

    def desencolar(self) -> Nodo[T] | None:
        """Retira el siguiente nodo, dando prioridad a los urgentes."""
        atendido: Nodo[T] | None = None

        if not self._urgente.esta_vacia():
            atendido = self._urgente.desencolar()
        else:
            atendido = self._normal.desencolar()

        return atendido

    def frente(self) -> Nodo[T] | None:
        """Obtiene el siguiente nodo que será atendido (Primero en la cola)."""
        frente = None

        if not self._urgente.esta_vacia():
            frente = self._urgente.frente()
        else:
            frente = self._normal.frente()

        return frente 

    def esta_vacia(self) -> bool:
        """Indica si las colas de urgentes y normales están vacías."""
        return self._normal.esta_vacia() and self._urgente.esta_vacia()

    def mostrar_nodos(self) -> None:
        """Imprime los nodos en las colas internas"""
        self._urgente.mostrar_nodos()
        self._normal.mostrar_nodos()

    def __len__(self) -> int:
        """Retorna el tamaño total de ambas colas internas."""
        return len(self._normal) + len(self._urgente)
