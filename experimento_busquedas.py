"""Compara la búsqueda de clientes en una lista enlazada y una tabla hash."""

import random
import time

from estructuras.lista_enlazada import ListaEnlazada
from estructuras.tabla_hash import TablaHash
from modelo.cliente import Cliente


def buscar_en_lista(clientes: ListaEnlazada[Cliente], codigo: int) -> Cliente | None:
    """Busca un cliente por su código recorriendo la lista desde el inicio."""
    nodo = None if clientes.esta_vacia() else clientes.obtener(0)
    while nodo is not None:
        cliente = nodo.obtener_dato()
        if cliente.codigo == codigo:
            return cliente
        nodo = nodo.obtener_siguiente()
    return None


def main() -> None:
    """Genera clientes y mide el tiempo de las mismas búsquedas en ambas estructuras."""
    generador = random.Random(2308)
    codigos = generador.sample(range(1, 1000000), 10000)
    consultas = generador.sample(codigos, 1000)
    clientes = ListaEnlazada()
    tabla = TablaHash()

    for codigo in codigos:
        cliente = Cliente(codigo, "Cliente", "1234567", "Centro")
        clientes.insertar_final(cliente)
        tabla.insertar(codigo, cliente)

    inicio = time.perf_counter()
    encontrados_lista = 0
    for codigo in consultas:
        if buscar_en_lista(clientes, codigo) is not None:
            encontrados_lista += 1
    tiempo_lista = time.perf_counter() - inicio

    inicio = time.perf_counter()
    encontrados_hash = 0
    for codigo in consultas:
        if tabla.buscar(codigo) is not None:
            encontrados_hash += 1
    tiempo_hash = time.perf_counter() - inicio

    print(f"Lista enlazada: {tiempo_lista:.6f} s; encontrados: {encontrados_lista}/1000")
    print(f"Tabla hash: {tiempo_hash:.6f} s; encontrados: {encontrados_hash}/1000")


if __name__ == "__main__":
    main()
