from typing import Generic, TypeVar
from estructuras.lista_enlazada import ListaEnlazada

T = TypeVar("T")

class _Entrada(Generic[T]):
    """Relaciona una clave con el valor almacenado en la tabla."""

    def __init__(self, clave: int, valor: T) -> None:
        self.clave = clave
        self.valor = valor


class TablaHash(Generic[T]):
    """Almacena datos por clave entera y maneja las colisiones por encadenamiento."""

    def __init__(self) -> None:
        self._capacidad = 11
        self._tabla = [None] * self._capacidad
        self._tamano = 0

    def _funcion_hash(self, clave: int) -> int:
        """Calcula la posición de una clave en el arreglo."""
        return clave % self._capacidad

    def insertar(self, clave: int, valor: T) -> None:
        """Inserta una clave o actualiza su valor si ya existe."""
        posicion = self._funcion_hash(clave)
        lista = self._tabla[posicion]
        nodo = None

        if lista is None:
            lista = ListaEnlazada()
            self._tabla[posicion] = lista

        if not lista.esta_vacia():
            nodo = lista.obtener(0)
        
        while nodo is not None:
            entrada = nodo.obtener_dato()
            if entrada.clave == clave:
                entrada.valor = valor
                return
            nodo = nodo.obtener_siguiente()

        lista.insertar_final(_Entrada(clave, valor))
        self._tamano += 1

        if self.factor_carga() > 0.75:
            self._redimensionar()

    def buscar(self, clave: int) -> T | None:
        """Retorna el valor de la clave o None si no se encuentra."""
        posicion = self._funcion_hash(clave)
        lista = self._tabla[posicion]
        valor = None

        if lista is None or lista.esta_vacia():
            return

        nodo = lista.obtener(0)

        while nodo is not None:
            entrada = nodo.obtener_dato()
            if entrada.clave == clave:
                valor = entrada.valor
                break
            nodo = nodo.obtener_siguiente()
        
        return valor

    def eliminar(self, clave: int) -> bool:
        """Elimina la clave y retorna True si existe, o False si no existe."""
        posicion = self._funcion_hash(clave)
        lista = self._tabla[posicion]

        if lista is None or lista.esta_vacia():
            return False

        nodo = lista.obtener(0)

        while nodo is not None:
            entrada = nodo.obtener_dato()

            if entrada.clave == clave:
                lista.eliminar(entrada)
                self._tamano -= 1

                if lista.esta_vacia():
                    self._tabla[posicion] = None
                
                return True
            
            nodo = nodo.obtener_siguiente()

        return False

    def factor_carga(self) -> float:
        """Retorna la cantidad de elementos dividida por la capacidad."""
        return self._tamano / self._capacidad

    def _redimensionar(self) -> None:
        """Amplía el arreglo y reubica los elementos según la nueva capacidad."""
        tabla_anterior = self._tabla
        self._capacidad = self._siguiente_primo(self._capacidad * 2)
        self._tabla = [None] * self._capacidad
        self._tamano = 0

        for lista in tabla_anterior:
            if lista is not None and not lista.esta_vacia():
                nodo = lista.obtener(0)
                while nodo is not None:
                    entrada = nodo.obtener_dato()
                    self.insertar(entrada.clave, entrada.valor)
                    nodo = nodo.obtener_siguiente()

    def _siguiente_primo(self, numero: int) -> int:
        """Retorna el primer número primo mayor o igual al número indicado."""
        candidato = numero
        divisor = 2

        while divisor * divisor <= candidato:
            if candidato % divisor == 0:
                candidato += 1
                divisor = 2
            else:
                divisor += 1

        return candidato
