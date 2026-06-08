# CVRP Heredia – Florida Bebidas

Aplicación en Streamlit para resolver el diseño semanal de distribución de Florida Bebidas en la provincia de Heredia.

## Enfoque

El trabajo usa únicamente la hoja **5. Heredia** del archivo base. El modelo minimiza la distancia total recorrida, usando la demanda semanal de Imperial, Pilsen y Tropical en pallets y una capacidad de **24 pallets por camión**.

## Archivos principales

- `app.py`: aplicación visual en Streamlit.
- `solver_engine.py`: modelo de optimización con SciPy MILP.
- `data/heredia_data.py`: datos fijos de Heredia extraídos del Excel.
- `data/Base_TrabajoGrupal_FloridaBebidas.xlsx`: archivo base del profesor.
- `docs/modelo_matematico.md`: explicación formal del modelo.
- `docs/guia_defensa.md`: guía corta para explicar el trabajo.
- `ampl/florida_heredia.mod`: modelo en sintaxis AMPL.
- `ampl/florida_heredia.dat`: datos de Heredia para AMPL.

## Cómo correr localmente

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Cómo subirlo a Streamlit Cloud

1. Crear un repositorio en GitHub.
2. Subir todos los archivos de esta carpeta.
3. Entrar a Streamlit Cloud.
4. Conectar el repositorio.
5. En **Main file path**, escribir:

```text
app.py
```

6. Deploy.

## Variables del modelo

- `X[i,j]`: cantidad de camiones que viajan del nodo `i` al nodo `j`.
- `Y[i,j]`: cantidad de pallets transportados del nodo `i` al nodo `j`.

## Restricciones incluidas

1. Balance de camiones: camiones que entran menos camiones que salen igual a 0.
2. Balance de pallets: pallets que entran menos pallets que salen igual a la demanda de cada cantón.
3. Gran M/capacidad: solo se puede transportar carga si hay camiones asignados.
4. Capacidad por camión: máximo 24 pallets por camión.
5. No se permiten viajes de un nodo hacia sí mismo.
6. `X[i,j]` es entero y `Y[i,j]` es no negativo.
