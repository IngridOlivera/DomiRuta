from estructuras.cola import Cola
from estructuras.nodo import Nodo

class ColaPrioridad:
    """Estructura con dos colas para gestionar urgentes y normales por separado."""

    def __init__(self) -> None:
        self._normal: Cola = Cola()
        self._urgente: Cola = Cola()

    def encolar(self, nodo: Nodo) -> None:
        """Añade un nuevo nodo a la cola correspondiente según su urgencia."""
        if nodo is None:
            return
        
        if nodo.obtener_dato().urgente:
            self._urgente.encolar(nodo)
        else:
            self._normal.encolar(nodo)

    def desencolar(self) -> Nodo | None:
        """Elimina el primer nodo de la cola que corresponde (Primero los urgentes)."""
        atendido: Nodo = None

        if not self._urgente.esta_vacia():
            atendido = self._urgente.desencolar()
        else:
            atendido = self._normal.desencolar()

        return atendido

    def frente(self):
        """Obtiene el siguiente nodo que será atendido (Primero en la cola)."""
        frente = None

        if not self._urgente.esta_vacia():
            frente = self._urgente.frente()
        else:
            frente = self._normal.frente()

        return frente 

    def esta_vacia(self):
        """Indica si ambas colas dentro de priroidad están vacias o no"""
        return self._normal.esta_vacia() and self._urgente.esta_vacia()

    def mostrar_nodos(self):
        """Imprime los nodos en las colas internas"""
        self._urgente.mostrar_nodos()
        self._normal.mostrar_nodos()

    def __len__(self):
        """Retorna el tamaño total de ambas colas internas."""
        return len(self._normal) + len(self._urgente)
