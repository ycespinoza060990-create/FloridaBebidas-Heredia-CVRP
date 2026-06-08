# Datos fijos de la hoja "5. Heredia" del archivo base.
CAPACIDAD_CAMION = 24
PRODUCTOS = ["Imperial", "Pilsen", "Tropical"]
NODOS = list(range(11))
CANTONES = {
    0: "CD Heredia",
    1: "Heredia",
    2: "Barva",
    3: "Santo Domingo",
    4: "Santa Bárbara",
    5: "San Rafael",
    6: "San Isidro",
    7: "Belén",
    8: "Flores",
    9: "San Pablo",
    10: "Sarapiquí",
}
DEMANDA_PRODUCTO = {
    0: {"Imperial": 0, "Pilsen": 0, "Tropical": 0},
    1: {"Imperial": 49, "Pilsen": 25, "Tropical": 25},
    2: {"Imperial": 18, "Pilsen": 9, "Tropical": 9},
    3: {"Imperial": 17, "Pilsen": 9, "Tropical": 9},
    4: {"Imperial": 15, "Pilsen": 7, "Tropical": 7},
    5: {"Imperial": 18, "Pilsen": 9, "Tropical": 9},
    6: {"Imperial": 9, "Pilsen": 4, "Tropical": 4},
    7: {"Imperial": 9, "Pilsen": 4, "Tropical": 4},
    8: {"Imperial": 8, "Pilsen": 4, "Tropical": 4},
    9: {"Imperial": 11, "Pilsen": 6, "Tropical": 6},
    10: {"Imperial": 25, "Pilsen": 13, "Tropical": 13},
}
DEMANDA_TOTAL = {i: sum(DEMANDA_PRODUCTO[i].values()) for i in NODOS}
DISTANCIAS = [
    [0, 0, 3, 5, 7, 5, 11, 10, 5, 5, 69],
    [0, 0, 3, 5, 7, 5, 11, 10, 5, 5, 69],
    [3, 3, 0, 7, 5, 5, 10, 11, 5, 7, 67],
    [5, 5, 7, 0, 12, 5, 9, 14, 10, 0, 71],
    [7, 7, 5, 12, 0, 10, 14, 9, 5, 12, 65],
    [5, 5, 5, 5, 10, 0, 5, 15, 10, 5, 66],
    [11, 11, 10, 9, 14, 5, 0, 20, 15, 9, 63],
    [10, 10, 11, 14, 9, 15, 20, 0, 5, 14, 74],
    [5, 5, 5, 10, 5, 10, 15, 5, 0, 10, 70],
    [5, 5, 7, 0, 12, 5, 9, 14, 10, 0, 71],
    [69, 69, 67, 71, 65, 66, 63, 74, 70, 71, 0],
]
# Coordenadas aproximadas solo para visualizar el grafo en la app, no para calcular distancias.
POSICIONES = {
    0: (0.0, 0.0), 1: (0.2, 0.1), 2: (-0.4, 0.6), 3: (0.9, -0.1),
    4: (-1.0, 0.5), 5: (0.1, 0.9), 6: (0.4, 1.3), 7: (-0.8, -0.6),
    8: (-0.5, -0.3), 9: (0.7, 0.0), 10: (2.8, 1.8)
}
