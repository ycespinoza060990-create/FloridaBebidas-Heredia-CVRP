# Modelo matemático – CVRP Heredia, Florida Bebidas

## Contexto

Florida Bebidas distribuye semanalmente tres productos: Imperial, Pilsen y Tropical. Para este grupo se trabaja únicamente la provincia de Heredia. El depósito corresponde al CD Heredia, ubicado como nodo 0, y los demás nodos representan los cantones de la provincia.

El objetivo del modelo es diseñar la distribución semanal minimizando la distancia total recorrida por los camiones, respetando la demanda de cada cantón y la capacidad de 24 pallets por camión.

## Conjuntos

- \(N\): conjunto de nodos, incluyendo el depósito y los cantones.
- \(C\): conjunto de cantones clientes, donde \(C = N \setminus \{0\}\).
- \(A\): conjunto de arcos posibles \((i,j)\), con \(i \neq j\).

## Parámetros

- \(c_{ij}\): distancia por carretera entre el nodo \(i\) y el nodo \(j\).
- \(d_i\): demanda total semanal del cantón \(i\), en pallets.
- \(Q\): capacidad de cada camión, igual a 24 pallets.
- \(M\): constante de acotamiento. En este caso se toma \(M = Q = 24\).

## Variables de decisión

- \(X_{ij}\): cantidad de camiones que viajan del nodo \(i\) al nodo \(j\).
- \(Y_{ij}\): cantidad de pallets transportados del nodo \(i\) al nodo \(j\).

## Función objetivo

\[
\min Z = \sum_{(i,j) \in A} c_{ij}X_{ij}
\]

La función objetivo minimiza la distancia total recorrida, ponderada por la cantidad de camiones que usan cada arco.

## Restricciones

### 1. Balance de camiones

\[
\sum_{i:(i,j) \in A} X_{ij} - \sum_{k:(j,k) \in A} X_{jk} = 0 \quad \forall j \in N
\]

Esta restricción asegura que los camiones que entran a cada nodo sean iguales a los camiones que salen. Así se evita que un camión quede “perdido” en un cantón.

### 2. Balance de pallets en cada cantón

\[
\sum_{i:(i,j) \in A} Y_{ij} - \sum_{k:(j,k) \in A} Y_{jk} = d_j \quad \forall j \in C
\]

Esta restricción obliga a que la diferencia entre pallets recibidos y enviados desde cada cantón sea exactamente su demanda semanal.

### 3. Balance de pallets en el depósito

\[
\sum_{k:(0,k) \in A} Y_{0k} - \sum_{i:(i,0) \in A} Y_{i0} = \sum_{j \in C} d_j
\]

El depósito debe despachar toda la demanda requerida por la provincia de Heredia.

### 4. Gran M y capacidad del camión

\[
Y_{ij} \leq QX_{ij} \quad \forall (i,j) \in A
\]

Como \(Q = 24\), esta restricción cumple dos funciones: activa el flujo solo si existen camiones asignados y limita la carga máxima transportada según la cantidad de camiones.

### 5. Dominio de las variables

\[
X_{ij} \in \mathbb{Z}_{+} \quad \forall (i,j) \in A
\]

\[
Y_{ij} \geq 0 \quad \forall (i,j) \in A
\]

La variable de camiones es entera porque no se pueden enviar fracciones de camión. La variable de pallets es no negativa porque no tendría sentido transportar cantidades negativas.

## Datos principales de Heredia

- Demanda total semanal: 359 pallets.
- Capacidad por camión: 24 pallets.
- Flota mínima teórica: \(\lceil 359/24 \rceil = 15\) camiones.
- Cantones clientes: 10.
- Depósito: CD Heredia, nodo 0.

## Interpretación

La solución indica cuántos camiones deben moverse por cada arco y cuántos pallets transportan. Si \(X_{ij}=0\), entonces \(Y_{ij}=0\), por lo que no hay carga moviéndose por rutas no seleccionadas. Si un arco tiene \(X_{ij}>0\), entonces el modelo puede enviar pallets por ese tramo, pero nunca superando 24 pallets por camión asignado.
