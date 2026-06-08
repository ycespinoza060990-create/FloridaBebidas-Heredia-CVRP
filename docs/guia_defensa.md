# Guía rápida para defender el modelo

El trabajo se enfocó únicamente en la provincia de Heredia, usando el CD Heredia como nodo 0. Los demás nodos representan los diez cantones de la provincia. La demanda se tomó en pallets semanales para los tres productos indicados: Imperial, Pilsen y Tropical.

El objetivo del modelo fue minimizar la distancia total recorrida por los camiones. Por eso, la función objetivo multiplica la distancia de cada arco por la cantidad de camiones asignados a ese arco. De esta forma, si una ruta se usa más veces, su distancia pesa más dentro del costo total del modelo.

La variable \(X_{ij}\) representa la cantidad de camiones que van desde el nodo \(i\) hasta el nodo \(j\). Se definió como variable entera porque no se puede enviar una fracción de camión. La variable \(Y_{ij}\) representa los pallets transportados entre esos mismos nodos.

La restricción de balance de camiones garantiza que todo camión que entra a un nodo también salga de ese nodo. La restricción de balance de pallets asegura que cada cantón reciba exactamente su demanda. Además, se aplicó la restricción \(Y_{ij} \leq 24X_{ij}\), que funciona como Gran M y como límite de capacidad, porque cada camión puede transportar máximo 24 pallets.

La demanda total de Heredia es de 359 pallets por semana. Como cada camión puede cargar 24 pallets, la flota mínima teórica es de 15 camiones. El modelo encuentra la forma óptima de mover esos camiones y pallets usando la matriz de distancias de la hoja Heredia.

La aplicación en Streamlit muestra los datos de demanda, la solución óptima, los arcos usados, la cantidad de camiones por tramo, los pallets transportados y una visualización de la red. Las coordenadas del gráfico son solo visuales; la optimización se calcula con la matriz de distancias oficial del Excel.
