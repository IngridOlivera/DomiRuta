from estructuras.nodo import Nodo

class Cola:
    """Estructura que permite encolar nodos para atenderlos en ordén de llegada"""

    def __init__(self) -> None:
        self._nodo: Nodo = None
        self._tamano: int = 0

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

        self._tamano += 1

    def desencolar(self) -> Nodo | None:
        """Elimina el primer nodo de la cola"""
        if self._nodo is None:
            return

        atendido = self._nodo
        self._nodo = atendido.obtener_siguiente()
        atendido.insertar_siguiente(None)

        self._tamano -= 1
        return atendido

    def frente(self) -> Nodo | None:
        """Retorna el nodo que está al frente de la cola"""
        return self._nodo

    def esta_vacia(self):
        """Retorna true si la cola está vacia o false si no."""
        return self._nodo is None

    def mostrar_nodos(self):
        nodo = self._nodo

        while nodo is not None:
            print(nodo.obtener_dato())
            nodo = nodo.obtener_siguiente()

    def __len__(self):
        return self._tamano