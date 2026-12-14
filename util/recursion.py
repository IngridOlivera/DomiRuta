from __future__ import annotations
from typing import TypeVar
from estructuras.nodo import Nodo

T = TypeVar("T")

def sumar_valores(nodo: Nodo[T]) -> float:
    """Suma los valores de los pedidos """

    # Caso base: no hay nodos para sumar 
    if nodo is None:
        return 0
    
    # Caso recursivo: suma el valor del pedido actual al total obtenido de los pedidos siguientes.
    # Es recursion lineal, ya que la suma se completa despues de la llamada recursiva.
    return nodo.obtener_dato().valor + sumar_valores(nodo.obtener_siguiente())


def contar_urgentes(nodo: Nodo[T] | None) -> int:
    """Cuenta cuantos pedidos tienen estado urgente."""

    # Caso base: No hay nodos, por lo tanto, no hay pedidos urgentes.
    if nodo is None:
        return 0

    urgentes = 0

    # Caso recursivo: Suma el pedido actual, segun sea urgente o no, al total de urgentes obtenidos de los pedidos siguientes.
    # Es recursion lineal, ya que el conteo se completa despues de la llamada recursiva.
    if nodo.obtener_dato().urgente:
        urgentes = 1

    return urgentes + contar_urgentes(nodo.obtener_siguiente())


def buscar_recursivo(nodo: Nodo[T] | None, dato: T) -> Nodo[T] | None:
    """Busca el nodo que corresponde al dato dado y lo retorna."""
    posicion = -1

    # Caso base: No existen nodos para validar o se llego al final sin encontrar el dato.
    if nodo is None:
        return posicion

    # Caso base: El nodo actual contiene el dato buscado.
    if nodo.obtener_dato() == dato:
        posicion += 1
    else:
        # Caso recursivo: Busca el dato para el nodo siguiente.
        # Es recursion de cola ya que retorna directamente el resultado de la llamada. 
        posicion += 1 + buscar_recursivo(nodo.obtener_siguiente(), dato)

    return posicion

def invertir_lista (nodo: Nodo[T] | None) -> Nodo [T] | None:
    """Retorna el ultimo nodo como la nueva cabeza y actualiza sus referencias
      para que la lista quede en orden inverso"""

    # Caso base: No hay nodos por lo tanto no hay nada que invertir.
    if nodo is None:
        return

    siguiente = nodo.obtener_siguiente()

    # Caso base: El nodo actual es el ultimo y sera la nueva cabeza.
    if siguiente is None:
        return nodo

    # Caso recursivo: Invierte el resto de la lista y añade el nodo actual al final.
    # Es recursion lineal, ya que las referencias entre nodos se ajustan despues de la llamada recursiva.
    nueva_cabeza = invertir_lista(siguiente)
    siguiente.insertar_siguiente(nodo)
    nodo.insertar_siguiente(None)

    return nueva_cabeza

