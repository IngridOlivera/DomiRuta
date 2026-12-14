from math import isfinite

from estructuras.lista_enlazada import ListaEnlazada
from estructuras.cola_prioridad import ColaPrioridad
from estructuras.nodo import Nodo
from estructuras.pila import Pila
from estructuras.tabla_hash import TablaHash
from modelo.cliente import Cliente
from modelo.operacion import Operacion
from modelo.pedido import EstadoPedido, Pedido
from servicios.directorio_clientes import DirectorioClientes
from util.recursion import sumar_valores, contar_urgentes

def registrar_cliente(clientes: TablaHash[Cliente], directorio: DirectorioClientes) -> None:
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

    cliente = Cliente(codigo, nombre, telefono, barrio)
    clientes.insertar(codigo, cliente)
    directorio.insertar(cliente)
    print(f"Cliente {nombre} registrado")

def buscar_cliente(clientes: TablaHash[Cliente], codigo: int) -> Cliente | None:
    """Busca un cliente por su código en la tabla hash."""
    return clientes.buscar(codigo)

def mostrar_clientes(clientes) -> None:
    """Muestra los clientes de un reporte o indica si no hay resultados."""
    encontrado = False

    for cliente in clientes:
        encontrado = True
        print(f"Código: {cliente.codigo} | Nombre: {cliente.nombre} | "
              f"Teléfono: {cliente.telefono} | Barrio: {cliente.barrio}")
        
    if not encontrado:
        print("No hay clientes para mostrar.")

def crear_pedido(clientes: TablaHash[Cliente], siguiente: int,
                 espera: ColaPrioridad, operaciones: Pila,
                 pedidos: ListaEnlazada[Pedido]) -> int:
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
    pedidos.insertar_final(pedido)
    espera.encolar(Nodo(pedido))
    operaciones.apilar(Nodo(Operacion("crear", pedido, None)))
    print(f"Pedido {siguiente} registrado.")
    return siguiente + 1

def buscar_pedido(pedidos: ListaEnlazada[Pedido], identificador: int) -> Pedido | None:
    """Busca un pedido por su identificador."""
    nodo = None
    pedido = None
    
    if not pedidos.esta_vacia():
        nodo = pedidos.obtener(0)

    while nodo is not None:
        pedido = nodo.obtener_dato()

        if pedido.id == identificador:
            break
        
        nodo = nodo.obtener_siguiente()

    if nodo is None:
        pedido = None
    
    return pedido

def asignar_pedido(espera: ColaPrioridad, operaciones: Pila) -> None:
    """Asigna el siguiente pedido según su prioridad."""
    nodo = espera.desencolar()
    if nodo is None:
        print("No hay pedidos en espera.")
        return
    pedido = nodo.obtener_dato()
    operacion = Operacion("asignar", pedido, pedido.estado)
    pedido.estado = EstadoPedido.ASIGNADO
    operaciones.apilar(Nodo(operacion))
    print(f"Pedido {pedido.id} asignado.")

def quitar_de_espera(espera: ColaPrioridad, pedido: Pedido) -> int:
    """Retira un pedido de su cola y retorna su posición anterior."""
    posicion = 0
    encontrada = -1
    nueva_espera = ColaPrioridad()
    nodo = espera.desencolar()

    while nodo is not None:
        if nodo.obtener_dato() is pedido:
            encontrada = posicion
            nodo = espera.desencolar()

        nueva_espera.encolar(nodo)
        nodo = espera.desencolar()
        posicion += 1

    while not nueva_espera.esta_vacia():
        espera.encolar(nueva_espera.desencolar())

    return encontrada

def restaurar_en_espera(espera: ColaPrioridad, pedido: Pedido, posicion: int) -> None:
    """Restaura un pedido en su posición anterior dentro de su prioridad."""
    indice = 0
    nueva_espera = ColaPrioridad()
    restaurado = Nodo(pedido)
    total_espera = len(espera)
    nodo = espera.desencolar()

    if nodo is None:
        nueva_espera.encolar(restaurado)

    while nodo is not None:
        if indice == posicion:
            nueva_espera.encolar(restaurado)

        nueva_espera.encolar(nodo)
        nodo = espera.desencolar()

        indice += 1

    if nodo is None and posicion > 0 and posicion == total_espera:
        nueva_espera.encolar(restaurado)

    while not nueva_espera.esta_vacia():
        espera.encolar(nueva_espera.desencolar())

def cancelar_pedido(pedidos: ListaEnlazada[Pedido], espera: ColaPrioridad,
                    operaciones: Pila) -> None:
    """Cancela un pedido y registra la operación para poder deshacerla."""
    identificador = int(input("Identificador del pedido: "))
    pedido = buscar_pedido(pedidos, identificador)

    if pedido is None:
        print("No se encontró el pedido.")
        return
    
    if pedido.estado in (EstadoPedido.CANCELADO, EstadoPedido.ENTREGADO):
        print("El pedido no se puede cancelar en su estado actual.")
        return
    
    operacion = Operacion("cancelar", pedido, pedido.estado)

    if pedido.estado == EstadoPedido.EN_ESPERA:
        operacion.posicion = quitar_de_espera(espera, pedido)

        if operacion.posicion == -1:
            print("El pedido no se encuentra en la cola de espera.")
            return
    
    pedido.estado = EstadoPedido.CANCELADO
    operaciones.apilar(Nodo(operacion))
    print(f"Pedido {pedido.id} cancelado.")

def deshacer(clientes: TablaHash[Cliente], espera: ColaPrioridad,
             operaciones: Pila, pedidos: ListaEnlazada[Pedido]) -> None:
    """Revierte la última operación realizada sobre un pedido."""
    if operaciones.esta_vacia():
        print("No hay operaciones para deshacer.")
        return
    
    operacion = operaciones.cima().obtener_dato()
    operaciones.desapilar()
    pedido = operacion.dato_afectado

    if operacion.tipo == "crear":
        quitar_de_espera(espera, pedido)
        cliente = buscar_cliente(clientes, pedido.codigo_cliente)
        cliente.historial.eliminar(pedido)
        pedidos.eliminar(pedido)
    elif operacion.tipo == "asignar":
        pedido.estado = operacion.estado_anterior
        restaurar_en_espera(espera, pedido, 0)
    elif operacion.tipo == "cancelar":
        pedido.estado = operacion.estado_anterior
        if pedido.estado == EstadoPedido.EN_ESPERA:
            restaurar_en_espera(espera, pedido, operacion.posicion)
    
    print(f"Se deshizo la operación {operacion.tipo} del pedido {pedido.id}.")

def mostrar_historial(clientes: TablaHash[Cliente]) -> None:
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
        print(f"Total de pedidos urgentes: {contar_urgentes(nodo_inicial)}")
    except RecursionError:
        print("El historial supera el límite de recursión para calcular el total.")

def main() -> None:
    """Ejecuta el menú de DomiRuta"""
    clientes: TablaHash[Cliente] = TablaHash()
    directorio = DirectorioClientes()
    pedidos: ListaEnlazada[Pedido] = ListaEnlazada()
    espera = ColaPrioridad()
    operaciones = Pila()
    siguiente = 1

    while True:
        print("\nDomiruta Manizales")
        print("1. Registrar cliente")
        print("2. Crear pedido")
        print("3. Ver historial de pedidos y total")
        print("4. Asignar siguiente pedido")
        print("5. Cancelar pedido")
        print("6. Ver cola de espera")
        print("7. Deshacer última operación")
        print("8. Buscar cliente por código")
        print("9. Ver clientes ordenados")
        print("10. Ver clientes por rango de códigos")
        print("0. Salir")
        opcion = input("Elige una opción: ").strip()

        try:
            if opcion == "1":
                registrar_cliente(clientes, directorio)
            elif opcion == "2":
                siguiente = crear_pedido(clientes, siguiente, espera, operaciones, pedidos)
            elif opcion == "3":
                mostrar_historial(clientes)
            elif opcion == "4":
                asignar_pedido(espera, operaciones)
            elif opcion == "5":
                cancelar_pedido(pedidos, espera, operaciones)
            elif opcion == "6":
                if espera.esta_vacia():
                    print("No hay pedidos en espera.")
                else:
                    espera.mostrar_nodos()
            elif opcion == "7":
                deshacer(clientes, espera, operaciones, pedidos)
            elif opcion == "8":
                codigo = int(input("Código del cliente: "))
                cliente = buscar_cliente(clientes, codigo)
                if cliente is None:
                    print("No se encontró el cliente.")
                else:
                    print(f"Código: {cliente.codigo} | Nombre: {cliente.nombre} | "
                          f"Teléfono: {cliente.telefono} | Barrio: {cliente.barrio}")
            elif opcion == "9":
                mostrar_clientes(directorio.clientes_ordenados())
            elif opcion == "10":
                inicio = int(input("Código inicial: "))
                fin = int(input("Código final: "))
                mostrar_clientes(directorio.clientes_en_rango(inicio, fin))
            elif opcion == "0":
                return
            else:
                print("Opción inválida.")
        except ValueError as error:
            print(f"Valor ingresado inválido: {error}")

if __name__ == "__main__":
    main()
