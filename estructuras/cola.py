from estructuras.nodo import Nodo

class Cola:

    def __init__(self) -> None:
        self._nodo: Nodo = None

    def encolar(self, nodo: Nodo) -> None:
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

    def desencolar(self) -> Nodo | None:
        """Elimina el primer nodo de la cola"""
        if self._nodo is None:
            return

        atendido = self._nodo
        self._nodo = self._nodo.obtener_siguiente()

        return atendido

    def frente(self) -> Nodo | None:
        return self._nodo

    def esta_vacia(self):
        return self._nodo is None