set NODES;
set ARCS within {NODES, NODES};
set CLIENTS within NODES;

param Q > 0;
param d {NODES} >= 0;
param c {ARCS} >= 0;

var X {ARCS} integer >= 0;  # cantidad de camiones
var Y {ARCS} >= 0;          # pallets transportados

minimize Distancia_Total:
    sum {(i,j) in ARCS} c[i,j] * X[i,j];

subject to Balance_Camiones {j in NODES}:
    sum {(i,jj) in ARCS: jj = j} X[i,jj]
  - sum {(jj,k) in ARCS: jj = j} X[jj,k] = 0;

subject to Balance_Pallets_Clientes {j in CLIENTS}:
    sum {(i,jj) in ARCS: jj = j} Y[i,jj]
  - sum {(jj,k) in ARCS: jj = j} Y[jj,k] = d[j];

subject to Balance_Pallets_Deposito:
    sum {(i,j) in ARCS: i = 0} Y[i,j]
  - sum {(i,j) in ARCS: j = 0} Y[i,j] = sum {j in CLIENTS} d[j];

subject to Capacidad_GranM {(i,j) in ARCS}:
    Y[i,j] <= Q * X[i,j];
