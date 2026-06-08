import math
import numpy as np
import pandas as pd
from scipy.optimize import Bounds, LinearConstraint, milp
from data.heredia_data import NODOS, CANTONES, DEMANDA_TOTAL, DISTANCIAS, CAPACIDAD_CAMION


def resolver_modelo(time_limit=120, mip_rel_gap=0.0):
    nodos = list(NODOS)
    dist = np.array(DISTANCIAS, dtype=float)
    demanda = dict(DEMANDA_TOTAL)
    arcs = [(i, j) for i in nodos for j in nodos if i != j]
    n_arcs = len(arcs)
    n_vars = 2 * n_arcs

    # Variables: primero X_ij = cantidad de camiones, luego Y_ij = pallets transportados.
    c = np.zeros(n_vars)
    c[:n_arcs] = [dist[i, j] for i, j in arcs]

    integrality = np.zeros(n_vars)
    integrality[:n_arcs] = 1  # X_ij entero.

    lower = np.zeros(n_vars)
    upper = np.full(n_vars, np.inf)

    constraints = []

    # 1) Balance de camiones: camiones que entran - camiones que salen = 0.
    rows = []
    rhs = []
    for n in nodos:
        row = np.zeros(n_vars)
        for idx, (i, j) in enumerate(arcs):
            if j == n:
                row[idx] += 1
            if i == n:
                row[idx] -= 1
        rows.append(row)
        rhs.append(0)

    # 2) Balance de pallets: entra - sale = demanda del cantón.
    # Para el CD, entra - sale = -demanda total, porque el CD despacha todos los pallets.
    demanda_total = sum(demanda[i] for i in nodos if i != 0)
    for n in nodos:
        row = np.zeros(n_vars)
        for idx, (i, j) in enumerate(arcs):
            y_idx = n_arcs + idx
            if j == n:
                row[y_idx] += 1
            if i == n:
                row[y_idx] -= 1
        rows.append(row)
        rhs.append(demanda[n] if n != 0 else -demanda_total)

    constraints.append(LinearConstraint(np.vstack(rows), np.array(rhs), np.array(rhs)))

    # 3 y 4) Gran M + capacidad: Y_ij <= 24 X_ij.
    rows = []
    lo = []
    hi = []
    for idx, _ in enumerate(arcs):
        row = np.zeros(n_vars)
        row[n_arcs + idx] = 1
        row[idx] = -CAPACIDAD_CAMION
        rows.append(row)
        lo.append(-np.inf)
        hi.append(0)
    constraints.append(LinearConstraint(np.vstack(rows), np.array(lo), np.array(hi)))

    res = milp(
        c=c,
        integrality=integrality,
        bounds=Bounds(lower, upper),
        constraints=constraints,
        options={"time_limit": time_limit, "mip_rel_gap": mip_rel_gap},
    )

    if not res.success:
        return {"success": False, "message": res.message}

    x = res.x[:n_arcs]
    y = res.x[n_arcs:]
    rows = []
    for idx, (i, j) in enumerate(arcs):
        camiones = int(round(x[idx]))
        pallets = float(y[idx])
        if camiones > 0 or pallets > 1e-6:
            rows.append({
                "Desde nodo": i,
                "Desde": CANTONES[i],
                "Hacia nodo": j,
                "Hacia": CANTONES[j],
                "Distancia km": float(dist[i, j]),
                "Camiones X_ij": camiones,
                "Pallets Y_ij": round(pallets, 2),
                "Capacidad usada %": round(100 * pallets / (CAPACIDAD_CAMION * camiones), 2) if camiones else 0,
                "Km ponderados": round(float(dist[i, j]) * camiones, 2),
            })

    rutas = pd.DataFrame(rows).sort_values(["Desde nodo", "Hacia nodo"]).reset_index(drop=True)
    camiones_salen_cd = int(round(rutas.loc[rutas["Desde nodo"] == 0, "Camiones X_ij"].sum()))
    camiones_entran_cd = int(round(rutas.loc[rutas["Hacia nodo"] == 0, "Camiones X_ij"].sum()))

    demanda_df = pd.DataFrame({
        "Nodo": nodos,
        "Cantón": [CANTONES[i] for i in nodos],
        "Demanda pallets": [DEMANDA_TOTAL[i] for i in nodos],
    })
    demanda_df = demanda_df[demanda_df["Nodo"] != 0].reset_index(drop=True)

    return {
        "success": True,
        "message": res.message,
        "objective": round(float(res.fun), 2),
        "rutas": rutas,
        "demanda": demanda_df,
        "camiones_salen_cd": camiones_salen_cd,
        "camiones_entran_cd": camiones_entran_cd,
        "flota_minima_teorica": math.ceil(sum(DEMANDA_TOTAL.values()) / CAPACIDAD_CAMION),
        "demanda_total": sum(DEMANDA_TOTAL.values()),
        "capacidad": CAPACIDAD_CAMION,
    }
