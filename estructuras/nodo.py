class Nodo:
    """Almacena los valores que se utiliaran en las estructuras"""

    def __init__(self, dato):
        self._dato = dato
        self._siguiente = None 

    def obtener_dato(self):
        """Metodo publico que permite obtener el valor almacenado en el nodo"""
        return self._dato

    def obtener_siguiente(self):
        """Metodo publico que permite obtener el siguiente nodo"""
        return self._siguiengte

    def insertar_siguiente(self, siguiente):
        """Metodo publico que permite asignar un nodo al siguiente"""
        self._siguiente = siguiente 