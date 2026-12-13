# Análisis - Fase 1

## Lista enlazada

Para almacenar los clientes se utiliza una lista enlazada. Cada nodo guarda un dato y una referencia al siguiente nodo. Además, cada cliente tiene una lista enlazada con su historial de pedidos.

La lista conserva una referencia al primer nodo y otra al último. Esto permite agregar un dato al final sin recorrer toda la lista. Para buscar un dato o llegar a una posición, en cambio, es necesario recorrer los nodos desde el inicio hasta encontrarlo o terminar la lista.

## Recursión

Las funciones recursivas trabajan con un nodo a la vez. Cada una tiene un caso base que permite detener las llamadas y un caso recursivo que continúa con el siguiente nodo.

- `sumar_valores` suma el valor de los pedidos del historial. Cuando no hay más nodos retorna cero y, al terminar las llamadas, se completan las sumas.
- `contar_urgentes` cuenta los pedidos marcados como urgentes. Al llegar al final retorna cero y suma uno por cada pedido urgente encontrado.
- `buscar_recursivo` busca un dato y retorna el nodo que lo contiene. Si llega al final sin encontrarlo, retorna `None`.
- `invertir_lista` cambia las referencias entre los nodos para invertir su orden y retorna la nueva cabeza. Si la lista está vacía, retorna `None`.

## Límite de recursión en Python

Python tiene un límite para la cantidad de llamadas recursivas que pueden estar activas al mismo tiempo. Este límite suele ser de alrededor de 1000 llamadas y se puede consultar con `sys.getrecursionlimit()`.

En DomiRuta, las funciones recursivas avanzan un nodo por cada llamada. Por eso, si un historial tiene muchos pedidos, se puede alcanzar el límite y generar un `RecursionError`. Cuando esto ocurre al calcular el total, el programa muestra un mensaje al usuario.

## Pruebas de la fase

En `pruebas.py` se comprueba el funcionamiento de la lista enlazada, incluyendo inserciones, búsquedas, eliminaciones y posiciones inválidas. También se prueban los dos casos mínimos del proyecto que corresponden a esta fase: eliminar de una lista vacía e invertir una lista de cuatro elementos. En la última ejecución disponible, las 16 pruebas pasaron.

## Comparación de búsqueda

Pendiente para la fase 2.
