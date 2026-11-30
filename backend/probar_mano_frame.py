import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

from procesamiento.lector_movimientos import cargar_movimiento


# ==================================================
# 1. Cargar movimiento
# ==================================================

print("Cargando movimiento: ew")

try:
    movimiento = cargar_movimiento("ew")

except Exception as error:
    print("ERROR al cargar el movimiento:")
    print(error)
    exit()

print("Movimiento cargado correctamente.")

frames = movimiento.shape[0]
puntos_por_frame = movimiento.shape[1]

print(f"Frames: {frames}")
print(f"Puntos por frame: {puntos_por_frame}")
print(f"Forma del movimiento: {movimiento.shape}")


# ==================================================
# 2. Conexiones de la mano
# ==================================================

J = [
    [
        0, 1, 2, 3, 0,
        5, 6, 7, 5,
        9, 10, 11, 9,
        13, 14, 15, 13,
        17, 18, 19, 0
    ],

    [
        1, 2, 3, 4, 5,
        6, 7, 8, 9,
        10, 11, 12, 13,
        14, 15, 16, 17,
        18, 19, 20, 17
    ]
]


# ==================================================
# 3. Crear figura 3D
# ==================================================

fig = plt.figure(figsize=(7, 7))

ax = fig.add_subplot(111, projection="3d")


# ==================================================
# 4. Obtener coordenadas
# ==================================================

X_todos = movimiento[:, :, 0]

# Invertimos Y como hacía nuestro código anterior
Y_todos = -movimiento[:, :, 1]

Z_todos = movimiento[:, :, 2]


# ==================================================
# 5. Límites
# ==================================================

ax.set_xlim(
    X_todos.min(),
    X_todos.max()
)

ax.set_ylim(
    Y_todos.min(),
    Y_todos.max()
)

ax.set_zlim(
    Z_todos.min(),
    Z_todos.max()
)


# ==================================================
# 6. Aspecto de la escena
# ==================================================

ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")

ax.set_title(
    "Seña LSM - E → W"
)


# ==================================================
# 7. Vista frontal
# ==================================================

ax.view_init(
    elev=0,
    azim=-90
)


# ==================================================
# 8. Crear puntos
# ==================================================

puntos = ax.scatter(
    [],
    [],
    [],
    s=40
)


# ==================================================
# 9. Crear líneas
# ==================================================

lineas = []

for i in range(len(J[0])):

    linea, = ax.plot(
        [],
        [],
        [],
        linewidth=2
    )

    lineas.append(linea)


# ==================================================
# 10. Actualizar animación
# ==================================================

def actualizar(frame):

    X = movimiento[frame, :, 0]

    Y = -movimiento[frame, :, 1]

    Z = movimiento[frame, :, 2]


    # ----------------------------------------------
    # Actualizar puntos
    # ----------------------------------------------

    puntos._offsets3d = (
        X,
        Y,
        Z
    )


    # ----------------------------------------------
    # Actualizar conexiones
    # ----------------------------------------------

    for i in range(len(J[0])):

        punto_a = J[0][i]

        punto_b = J[1][i]

        lineas[i].set_data(
            [
                X[punto_a],
                X[punto_b]
            ],
            [
                Y[punto_a],
                Y[punto_b]
            ]
        )

        lineas[i].set_3d_properties(
            [
                Z[punto_a],
                Z[punto_b]
            ]
        )


    # ----------------------------------------------
    # Título
    # ----------------------------------------------

    ax.set_title(
        f"Seña LSM: E → W | Frame {frame + 1}/{frames}"
    )

    return [puntos] + lineas


# ==================================================
# 11. Crear animación
# ==================================================

animacion = FuncAnimation(
    fig,
    actualizar,
    frames=frames,
    interval=100,
    blit=False,
    repeat=True
)


# ==================================================
# 12. Mostrar
# ==================================================

plt.show()