from math import isfinite

from estructuras.lista_enlazada import ListaEnlazada
from modelo.cliente import Cliente
from modelo.pedido import EstadoPedido, Pedido
from util.recursion import sumar_valores

def registrar_cliente(clientes: ListaEnlazada[Cliente]) -> None:
    """Registra un cliente con un código único"""
    codigo = int(input("Código del cliente: "))

    if buscar_cliente(clientes, codigo) is not None:
        print("Ya existe un cliente con ese código.")
        return
    
    nombre = input("Nombre: ").strip()
    telefono = input("Telefono: ").strip()
    barrio = input("Barrio: ").strip()

    if not (nombre and telefono and barrio):
        raise ValueError("El nombre, el teléfono y el barrio son requeridos")

    clientes.insertar_final(Cliente(codigo, nombre, telefono, barrio))
    print(f"Cliente {nombre} registrado")

def buscar_cliente(clientes: ListaEnlazada[Cliente], codigo: int) -> Cliente | None:
    """Busca un cliente por su código en la lista enlazada."""
    nodo = None

    if clientes is not None and not clientes.esta_vacia():
        nodo = clientes.obtener(0)

    while nodo is not None:
        cliente = nodo.obtener_dato()

        if cliente.codigo == codigo:
            return cliente

        nodo = nodo.obtener_siguiente()

    return None

def crear_pedido(clientes: ListaEnlazada[Cliente], siguiente: int) -> int:
    """Agrega un pedido al historial y devuelve el siguiente id que podrá usarse"""
    codigo = int(input("Código del cliente: "))
    cliente = buscar_cliente(clientes, codigo)

    if cliente is None:
        print("No se encontró el cliente.")
        return siguiente

    descripcion = input("Descripción del pedido: ").strip()
    valor = float(input("Valor del pedido: ").strip().replace(",", "."))
    barrio_destino = input("Barrio de destino: ").strip()
    urgente = input("¿Es urgente? (s/n): ").strip().lower()

    if not (descripcion and barrio_destino):
        raise ValueError("La descripción y el barrio destino son requeridos.")
    if not isfinite(valor) or valor < 0:
        raise ValueError("El valor ingresado no es válido.")
    if urgente != "s" and urgente != "n":
        raise ValueError("Para indicar si el pedido es urgente o no, se debe escribir 's' o 'n'.")
    
    pedido = Pedido(siguiente, codigo, descripcion, valor, barrio_destino, urgente == "s", EstadoPedido.EN_ESPERA)
    cliente.historial.insertar_final(pedido)
    print(f"Pedido {siguiente} registrado.")
    return siguiente + 1

def mostrar_historial(clientes: ListaEnlazada[Cliente]) -> None:
    """Muestra los pedidos del cliente y calcula el total de sus pedidos."""
    codigo = int(input("Código del cliente: "))
    cliente = buscar_cliente(clientes, codigo)

    if cliente is None:
        print("No se encontró el cliente.")
        return

    print(f"\nHistorial de {cliente.nombre}")
    nodo_inicial = None

    if cliente.historial is not None and not cliente.historial.esta_vacia():
        nodo_inicial = cliente.historial.obtener(0)

    if nodo_inicial is None:
        print("El cliente aún no tiene pedidos.")

    nodo = nodo_inicial

    while nodo is not None:
        pedido = nodo.obtener_dato()
        print(str(pedido))
        nodo = nodo.obtener_siguiente()

    try:
        print(f"Total de pedidos: {sumar_valores(nodo_inicial):.2f}")
    except RecursionError:
        print("El historial supera el límite de recursión para calcular el total.")

def main() -> None:
    """Ejecuta el menú de DomiRuta"""
    clientes: ListaEnlazada[Cliente] = ListaEnlazada()
    siguiente = 1

    while True:
        print("\nDomiruta Manizales")
        print("1. Registrar cliente")
        print("2. Crear pedido")
        print("3. Ver historial de pedidos y total")
        print("0. Salir")
        opcion = input("Elige una opción: ").strip()

        try:
            if opcion == "1":
                registrar_cliente(clientes)
            elif opcion == "2":
                siguiente = crear_pedido(clientes, siguiente)
            elif opcion == "3":
                mostrar_historial(clientes)
            elif opcion == "0":
                return
            else:
                print("Opción inválida.")
        except ValueError as error:
            print(f"Valor ingresado inválido: {error}")

if __name__ == "__main__":
    main()
