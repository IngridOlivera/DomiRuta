from __future__ import annotations
from typing import Generic, TypeVar
from estructuras.nodo import Nodo
from util.recursion import buscar_recursivo

T = TypeVar("T")
class ListaEnlazada(Generic[T]):
    """Almacena elementos en nodos enlazados"""

    def __init__ (self) -> None:
        self._cabeza: Nodo[T] | None = None
        self._ultimo:  Nodo[T] | None = None
        self._tamano:int = 0

    def insertar_inicio(self, dato: T) -> None:
        """Metodo que permite insertar un nodo al inicio de la lista,
         validando que si ya el inicio tiene un valor este dato no se pierda"""
        nuevo_dato = Nodo(dato)
        
        if self._cabeza is None:
            self._cabeza = nuevo_dato
            self._ultimo = self._cabeza
        else: 
            dato_temporal = self._cabeza
            self.cabeza = nuevo_dato
            self._cabeza.insertar_siguiente(dato_temporal)
            
        self._tamano += 1

    def insertar_final(self, dato: T) -> None:
        """Agregar un dato al final de la lista , validando que si ya existe un valor al ultimo 
        se actualice correctamente"""
        nuevo_dato = Nodo(dato)

        if self._ultimo is None:
            self._cabeza = nuevo_dato
            self._ultimo = self._cabeza
        else:
            dato_temporal = self._ultimo
            dato_temporal.insertar_siguiente(nuevo_dato)
            self._ultimo = nuevo_dato

        self._tamano +=1

    def insertar_en(self, pos: int, dato: T) -> None:
        """Inserta un dato en la posicion indicada, calidando que la posicion exista en la lista"""

        if pos < 0 or pos >= self._tamano:
            raise IndexError("La posicion indicada no existe en la lista")

        if pos == 0:
            self.insertar_inicio(dato)
        else:
            nuevo_dato = Nodo(dato)
            pos_actual = 0
            nodo_anterior = self._cabeza

            while pos_actual < pos - 1:
                nodo_anterior = nodo_anterior.obtener_siguiente()
                pos_actual += 1

            nodo_siguiente = nodo_anterior.obtener_siguiente()
            nuevo_dato.insertar_siguiente(nodo_siguiente)
            nodo_anterior.insertar_siguiente(nuevo_dato)
            self._tamano += 1

    def eliminar(self, dato:T) -> bool:
        """Elimina el nodo que corresponde con el dato ingresado"""
        posicion_nodo = self.buscar(dato)
        nodo_reemplazo = None
        eliminado = True

        if posicion_nodo == -1:
            eliminado = False

        elif posicion_nodo == 0:
            self._cabeza = self._cabeza.obtener_siguiente()
            self._tamano -= 1
        else:
            nodo_anterior = self.obtener(posicion_nodo -1)
            nodo_actual = nodo_anterior.obtener_siguiente()
            nodo_siguiente = nodo_actual.obtener_siguiente()
            nodo_anterior.insertar_siguiente(nodo_siguiente)
            nodo_reemplazo =nodo_anterior
            self._tamano -= 1

        if eliminado and posicion_nodo == self._tamano:
            self._ultimo = nodo_reemplazo

        return eliminado


    def buscar(self, dato:T) ->int:
        """Busca si el dato ingresado existe en la lista y retorna su posicion o -1
          en caso de que no exista"""

        posicion = 0
        nodo_actual = self._cabeza

        while nodo_actual is not None:
            
            if nodo_actual.obtener_dato()  == dato:
                break

            nodo_actual = nodo_actual.obtener_siguiente()
            posicion += 1

        if nodo_actual is None:
            posicion = -1

        return posicion

    def obtener(self, pos:int) -> Nodo[T]:
        """Retorna el nodo que corresponde a la posicion ingresada o lanza indexError
          en caso de que la posicion no sea valida"""
        posicion_actual = 0
        nodo_buscado = self._cabeza

        if self._cabeza is None or pos < 0 or pos >= self._tamano:
            raise IndexError("La posicion indicada no es valida")

        while posicion_actual != pos:
            posicion_actual += 1
            nodo_buscado = nodo_buscado.obtener_siguiente()

        return nodo_buscado
    
    def __len__(self) -> int:
        """Retorna la longitud de la lista"""
        return self._tamano

    def esta_vacia(self) -> bool:
        """Indica con True o False si la lista contiene o no datos"""
        esta_vacia = False

        if self._tamano == 0:
            esta_vacia = True

        return esta_vacia 
    
    def __str__(self) -> str:
        """Devuelve la lista como texto"""
        str_lista = "{"
        nodo_actual = self._cabeza

        for i in range (self._tamano):
            str_lista += str(nodo_actual.obtener_dato())

            if i < (self._tamano - 1):
                str_lista += ","

            nodo_actual = nodo_actual.obtener_siguiente()

        str_lista += "}"

        return str_lista




