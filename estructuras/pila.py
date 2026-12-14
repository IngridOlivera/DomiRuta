from modelo.operacion import Operacion
from estructuras.nodo import Nodo

class Pila:

    def __init__(self) -> None:
        self._operacion: Operacion = None
        self._cima: Nodo = None
        self._tamano: int = 0

    def apilar(self, nodo: Nodo) -> None:
        """Añade un nuevo nodo a la pila."""
        if self.esta_vacia():
            self._cima = nodo
        else:
            cima_anterior = self._cima
            nodo.insertar_siguiente(cima_anterior)
            self._cima = nodo

        self._tamano += 1

    def desapilar(self) -> None:
        """Elimina un nodo de la pila."""
        if self.esta_vacia():
            IndexError("La pila está vacia.")

        self._cima = self._cima.obtener_siguiente()
        self._tamano -= 1

    def cima(self) -> None:
        """Retorna el nodo que está en la cima de la pila."""
        return self._cima

    def esta_vacia(self) -> None:
        """Retorna true si la pila está vacia o false si no."""
        return self._tamano == 0

    def __len__(self) -> int:
        """Regtorna la longitud de la pila."""
        return self._tamano
