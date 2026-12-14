from estructuras.cola import Cola
from estructuras.nodo import Nodo

class ColaPrioridad:

    def __init__(self) -> None:
        self._normal: Cola = Cola()
        self._urgente: Cola = Cola()

    def encolar(self, nodo: Nodo) -> None:
        if nodo.obtener_dato().urgente:
            self._urgente.encolar(nodo)
        else:
            self._normal.encolar(nodo)

    def desencolar(self) -> Nodo | None:
        atendido: Nodo = None

        if not self._urgente.esta_vacia():
            atendido = self._urgente.desencolar
        else:
            atendido = self._normal.desencolar()

        return atendido

    def frente(self):
        frente = None

        if not self._urgente.esta_vacia():
            frente = self._urgente.frente()
        else:
            frente = self._normal.frente()

        return frente 
