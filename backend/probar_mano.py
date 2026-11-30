from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

ARCHIVO = (
    Path(__file__).resolve().parent
    / "movimientos"
    / "ew.txt"
)

if not ARCHIVO.exists():
    print("ERROR: no se encontró el archivo")
    print(f"Ruta buscada: {ARCHIVO}")
    exit()


print("Archivo encontrado correctamente.")
print(f"Ruta: {ARCHIVO}")

datos = np.loadtxt(ARCHIVO)

print(f"\nForma original: {datos.shape}")

puntos_por_frame = 21

total_puntos = datos.shape[0]

if total_puntos % puntos_por_frame != 0:
    print("ERROR: cantidad de puntos incorrecta.")
    exit()

frames = total_puntos // puntos_por_frame

movimiento = datos.reshape(
    frames,
    puntos_por_frame,
    3
)

print(f"Frames: {frames}")
print(f"Puntos por frame: {puntos_por_frame}")
print(f"Forma del movimiento: {movimiento.shape}")

J = [
    [0, 1, 2, 3, 0, 5, 6, 7, 5, 9, 10, 11, 9, 13, 14, 15, 13, 17, 18, 19, 0],
    [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 17]
]

frame = movimiento[0]

X = frame[:, 0]
Y = -frame[:, 1]
Z = frame[:, 2]

fig = plt.figure()
ax = fig.add_subplot(111, projection="3d")
ax.scatter(
    X,
    Y,
    Z
)

for i in range(len(J[0])):
    punto_a = J[0][i]
    punto_b = J[1][i]

    ax.plot(
        [X[punto_a], X[punto_b]],
        [Y[punto_a], Y[punto_b]],
        [Z[punto_a], Z[punto_b]]
    )

ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")

ax.set_title("Mano - Frame 0")

plt.show()