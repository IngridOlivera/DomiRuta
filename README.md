# DomiRuta

Proyecto para la asignatura Estructuras de Datos Aplicadas de la Universidad de Caldas. El sistema permite gestionar pedidos de domicilio por consola y utiliza estructuras de datos implementadas desde cero.

## Integrante

Ingri Brillid Olivera Esquivel.

## Requisitos

- Python 3.10 o superior. El proyecto se probó con Python 3.14.7.
- No es necesario instalar paquetes externos.

## Ejecución

Desde una terminal ubicada en la carpeta principal del proyecto, ejecutar:

```bash
python main.py
```

## Menú actual

1. **Registrar cliente:** solicita código, nombre, teléfono y barrio. El código no debe estar registrado previamente.
2. **Crear pedido:** busca al cliente por su código y agrega el pedido a su historial.
3. **Ver historial de pedidos y total:** muestra los pedidos del cliente y calcula el total de sus valores de forma recursiva.
4. **Asignar siguiente pedido:** asigna el pedido que sigue en la cola de prioridad.
5. **Cancelar pedido:** busca el pedido por identificador y cambia su estado a cancelado.
6. **Ver cola de espera:** muestra primero los pedidos urgentes y luego los normales.
7. **Deshacer última operación:** revierte la creación, asignación o cancelación más reciente.
8. **Buscar cliente por código:** consulta los datos del cliente en la tabla hash.
0. **Salir:** termina la ejecución del programa.

Los datos se guardan en memoria durante la ejecución; al cerrar el programa se pierden.

## Pruebas

Para ejecutar las pruebas disponibles:

```bash
python pruebas.py
```

El archivo incluye pruebas de la lista enlazada y los casos mínimos disponibles de las fases 1 y 2, incluidos la prioridad de los pedidos, deshacer una cancelación y las colisiones y el redimensionamiento de la tabla hash.

Para repetir la comparación de búsquedas entre la lista y la tabla hash:

```bash
python experimento_busquedas.py
```

Los resultados de una ejecución se encuentran en `ANALISIS.md`.

## Estado del proyecto

Se implementaron los nodos, la lista enlazada, las funciones recursivas, la pila, las colas y la tabla hash. Los clientes se buscan por código en la tabla hash y cada cliente tiene una lista con su historial de pedidos. El árbol binario corresponde a la fase 3.
