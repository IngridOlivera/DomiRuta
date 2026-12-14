# Análisis

## Lista enlazada

En la primera fase se utilizó una lista enlazada para guardar los clientes. En la fase 2, esta lista se reemplaza por una tabla hash para buscar los clientes por su código. La lista enlazada se sigue utilizando para guardar el historial de pedidos de cada cliente y para las colisiones de la tabla hash.

Cada nodo guarda un dato y una referencia al siguiente nodo. La lista tiene una referencia al primero y otra al último, por lo que puede agregar un dato al final sin recorrerla. Para buscar un dato o llegar a una posición, se recorren los nodos desde el inicio.

## Recursión

Las funciones recursivas trabajan con un nodo a la vez. Cada una tiene un caso base que permite detener las llamadas y un caso recursivo que continúa con el siguiente nodo.

- `sumar_valores` suma el valor de los pedidos del historial. Cuando no hay más nodos retorna cero y, al terminar las llamadas, se completan las sumas.
- `contar_urgentes` cuenta los pedidos marcados como urgentes. Al llegar al final retorna cero y suma uno por cada pedido urgente encontrado.
- `buscar_recursivo` busca un dato y retorna su posición. Si llega al final sin encontrarlo, retorna `-1`.
- `invertir_lista` cambia las referencias entre los nodos para invertir su orden y retorna la nueva cabeza. Si la lista está vacía, retorna `None`.

## Límite de recursión en Python

Python tiene un límite para la cantidad de llamadas recursivas que pueden estar activas al mismo tiempo. Este límite suele ser de alrededor de 1000 llamadas y se puede consultar con `sys.getrecursionlimit()`.

En DomiRuta, las funciones recursivas avanzan un nodo por cada llamada. Por eso, si un historial tiene muchos pedidos, se puede alcanzar el límite y generar un `RecursionError`. Cuando esto ocurre al calcular el total, el programa muestra un mensaje al usuario.

## Pila y deshacer operaciones

La pila guarda las operaciones realizadas sobre los pedidos. Como el último elemento que se apila es el primero que se retira, permite deshacer la operación más reciente. En el sistema se registra la creación, la asignación y la cancelación de pedidos, junto con la información necesaria para revertir cada una.

## Colas y prioridad de pedidos

Los pedidos que se crean se agregan a una cola de prioridad. Para implementarla se usaron dos colas internas: una para los urgentes y otra para los normales. Se eligió esta forma porque permite separar los dos tipos de pedidos y conservar el orden de llegada dentro de cada grupo.

Al asignar un pedido, primero se revisa la cola de urgentes. Si está vacía, se toma el primer pedido de la cola normal. El pedido asignado cambia su estado a `ASIGNADO`.

## Tabla hash

En la fase 2 se incorporó una tabla hash para registrar y buscar clientes por código. La tabla comienza con un arreglo de 11 posiciones y calcula la posición de cada código con `codigo % capacidad`.

Si dos códigos producen la misma posición, se guardan en una lista enlazada dentro de esa posición, esto se conoce como encadenamiento por colisión.

El factor de carga se calcula dividiendo la cantidad de elementos entre la capacidad. Cuando supera 0,75, se crea un arreglo más grande y se vuelven a ubicar los elementos con la nueva capacidad. La primera ampliación pasa de 11 a 23 posiciones.

## Comparación de búsqueda

Se generaron 10.000 clientes con códigos diferentes y se guardaron los mismos datos en una lista enlazada y una tabla hash. Después se seleccionaron 1.000 códigos existentes y se buscaron en ambas estructuras. Para la lista se usó un recorrido iterativo que compara el código de cada cliente. Para medir los tiempos se utilizó `time.perf_counter()`; la medición incluye las búsquedas, no la creación de los clientes.

| Estructura | Tiempo para 1.000 búsquedas | Clientes encontrados |
|---|---:|---:|
| Lista enlazada | 0,524648 segundos | 1.000 de 1.000 |
| Tabla hash | 0,000891 segundos | 1.000 de 1.000 |

En esta ejecución, la tabla hash fue más rápida. La lista enlazada debe recorrer los nodos hasta encontrar cada cliente, mientras que la tabla calcula una posición y busca entre los elementos que quedaron allí. El resultado puede variar según el equipo, las colisiones y la cantidad de datos.

Para repetir el experimento se puede ejecutar `python experimento_busquedas.py`. Se usó una semilla fija para generar los códigos y poder repetir las mismas búsquedas.

## Árbol binario de búsqueda

En la fase 3 se incorporó un árbol binario de búsqueda para organizar los clientes por código. En cada nodo, los códigos menores se ubican en la rama izquierda y los mayores en la derecha. Los clientes se comparan por su código, lo que permite mantenerlos ordenados.

El árbol permite insertar, buscar y eliminar datos. Para eliminar se tienen en cuenta los casos de un nodo sin hijos, con un hijo o con dos hijos. También permite calcular la altura, contar nodos y hojas, y hacer recorridos en preorden, inorden, postorden y por niveles. La altura se mide en aristas: un árbol vacío tiene altura -1 y uno con solo la raíz tiene altura 0.

El directorio utiliza el recorrido inorden para mostrar los clientes de menor a mayor código. Para el reporte por rango solo se recorren las ramas que pueden contener clientes entre los límites indicados. La tabla hash se sigue utilizando para buscar un cliente por código.

## Pruebas

En `pruebas.py` se revisan las operaciones de la lista enlazada y los ocho casos mínimos del proyecto. Entre ellos están la cancelación y su reversión, la prioridad de los pedidos, las colisiones y el redimensionamiento de la tabla hash, y el recorrido y la eliminación de la raíz del árbol.

También hay pruebas adicionales para los métodos y recorridos del árbol y los reportes del directorio. En la última ejecución pasaron las 30 pruebas.
