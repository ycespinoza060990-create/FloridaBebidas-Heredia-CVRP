import math
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from solver_engine import resolver_modelo
from data.heredia_data import CANTONES, DEMANDA_PRODUCTO, DEMANDA_TOTAL, DISTANCIAS, POSICIONES, CAPACIDAD_CAMION

st.set_page_config(page_title="CVRP Heredia | Florida Bebidas", page_icon="🚚", layout="wide")

st.markdown("""
<style>
    .main {background-color: #f7f9fc;}
    .block-container {padding-top: 1.3rem;}
    h1, h2, h3 {color: #173B70;}
    .metric-card {
        background: white; padding: 18px; border-radius: 16px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.08); border-left: 6px solid #173B70;
    }
    .note-box {
        background: #eef5ff; padding: 14px 18px; border-radius: 12px;
        border: 1px solid #c9dcf6; color: #173B70;
    }
</style>
""", unsafe_allow_html=True)

st.title("🚚 Modelo CVRP para Heredia – Florida Bebidas")
st.caption("Distribución semanal de Imperial, Pilsen y Tropical desde el CD Heredia hacia los cantones de la provincia.")

with st.sidebar:
    st.header("Configuración")
    st.write("Provincia fija del trabajo: **Heredia**")
    st.write(f"Capacidad por camión: **{CAPACIDAD_CAMION} pallets**")
    time_limit = st.slider("Tiempo máximo de optimización (segundos)", 10, 180, 120, 10)
    solve_button = st.button("Resolver modelo óptimo", type="primary")

# Datos base
productos_df = pd.DataFrame([
    {"Nodo": i, "Cantón": CANTONES[i], **DEMANDA_PRODUCTO[i], "Demanda total": DEMANDA_TOTAL[i]}
    for i in CANTONES if i != 0
])

dist_df = pd.DataFrame(DISTANCIAS, index=[CANTONES[i] for i in CANTONES], columns=[CANTONES[i] for i in CANTONES])

total_demanda = int(productos_df["Demanda total"].sum())
flota_min = math.ceil(total_demanda / CAPACIDAD_CAMION)

c1, c2, c3, c4 = st.columns(4)
c1.metric("Demanda total", f"{total_demanda} pallets")
c2.metric("Capacidad camión", f"{CAPACIDAD_CAMION} pallets")
c3.metric("Flota mínima teórica", f"{flota_min} camiones")
c4.metric("Cantones atendidos", "10")

st.markdown("---")

st.subheader("📦 Demanda semanal por cantón")
col_a, col_b = st.columns([1.1, 1])
with col_a:
    fig_demanda = px.bar(productos_df, x="Cantón", y=["Imperial", "Pilsen", "Tropical"],
                         title="Demanda por producto y cantón", labels={"value": "Pallets", "variable": "Producto"})
    fig_demanda.update_layout(height=430, legend_title_text="Producto")
    st.plotly_chart(fig_demanda, use_container_width=True)
with col_b:
    st.dataframe(productos_df, use_container_width=True, hide_index=True)

st.subheader("🧮 Modelo implementado")
st.markdown("""
<div class="note-box">
El modelo minimiza la distancia total ponderada por cantidad de camiones. Se usan dos variables: 
<b>Xᵢⱼ</b> = cantidad de camiones que viajan de i a j, y <b>Yᵢⱼ</b> = pallets transportados de i a j. 
Las restricciones incluidas son: balance de camiones, balance de pallets por cantón, Gran M/capacidad de 24 pallets, no negatividad y camiones enteros.
</div>
""", unsafe_allow_html=True)

if solve_button:
    with st.spinner("Resolviendo el modelo de optimización..."):
        resultado = resolver_modelo(time_limit=time_limit)
else:
    # También se resuelve automáticamente para que la app muestre resultados al abrir.
    with st.spinner("Cargando solución óptima inicial..."):
        resultado = resolver_modelo(time_limit=120)

if not resultado["success"]:
    st.error(f"No se encontró solución: {resultado['message']}")
    st.stop()

st.markdown("---")
st.subheader("✅ Resultado óptimo")
r1, r2, r3, r4 = st.columns(4)
r1.metric("Distancia total objetivo", f"{resultado['objective']} km")
r2.metric("Camiones que salen del CD", resultado["camiones_salen_cd"])
r3.metric("Camiones que regresan al CD", resultado["camiones_entran_cd"])
r4.metric("Demanda satisfecha", f"{resultado['demanda_total']} pallets")

rutas = resultado["rutas"]

st.subheader("🛣️ Arcos seleccionados por el modelo")
st.dataframe(rutas, use_container_width=True, hide_index=True)

csv = rutas.to_csv(index=False).encode("utf-8")
st.download_button("Descargar solución en CSV", csv, "solucion_heredia_cvrp.csv", "text/csv")

st.subheader("📍 Visualización de la red óptima")
fig = go.Figure()
for _, row in rutas.iterrows():
    i, j = int(row["Desde nodo"]), int(row["Hacia nodo"])
    x0, y0 = POSICIONES[i]
    x1, y1 = POSICIONES[j]
    fig.add_trace(go.Scatter(
        x=[x0, x1], y=[y0, y1], mode="lines",
        line=dict(width=max(1, min(6, row["Camiones X_ij"])), color="rgba(23,59,112,0.45)"),
        hoverinfo="text",
        text=f"{row['Desde']} → {row['Hacia']}<br>Camiones: {row['Camiones X_ij']}<br>Pallets: {row['Pallets Y_ij']}<br>Distancia: {row['Distancia km']} km",
        showlegend=False,
    ))

node_x = [POSICIONES[i][0] for i in CANTONES]
node_y = [POSICIONES[i][1] for i in CANTONES]
node_text = [f"{i} - {CANTONES[i]}<br>Demanda: {DEMANDA_TOTAL[i]} pallets" for i in CANTONES]
node_size = [22 if i == 0 else 12 + DEMANDA_TOTAL[i] / 6 for i in CANTONES]
fig.add_trace(go.Scatter(
    x=node_x, y=node_y, mode="markers+text", text=[str(i) for i in CANTONES],
    textposition="middle center", hovertext=node_text, hoverinfo="text",
    marker=dict(size=node_size, line=dict(width=1, color="white")), showlegend=False
))
fig.update_layout(height=560, title="Red de distribución óptima según el modelo", xaxis=dict(visible=False), yaxis=dict(visible=False), plot_bgcolor="white")
st.plotly_chart(fig, use_container_width=True)

st.subheader("📏 Matriz de distancias usada")
st.dataframe(dist_df, use_container_width=True)

st.info("Nota: la visualización usa coordenadas aproximadas solo para dibujar la red. La optimización usa exclusivamente la matriz de distancias de la hoja Heredia.")
