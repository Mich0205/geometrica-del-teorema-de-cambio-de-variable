import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from io import BytesIO
from PIL import Image

st.set_page_config(page_title="Cambio de Variable - Animación", layout="wide")

st.title("🎞️ Interpretación Geométrica del Teorema de Cambio de Variable")
st.write("Selecciona una dimensión para mostrar la animación correspondiente.")

# ===========================================================
#     FUNCIÓN PARA CONVERTIR ANIMACIÓN A GIF
# ===========================================================
def anim_to_gif(anim, dpi=80):
    buffer = BytesIO()
    anim.save(buffer, writer='pillow', dpi=dpi)
    buffer.seek(0)
    return buffer

# ===========================================================
#     ANIMACIÓN EN 1 DIMENSIÓN
# ===========================================================
def animacion_1d():
    fig, ax = plt.subplots(figsize=(6,3))
    x = np.linspace(-3,3,400)
    y = 2*x  # Transformación lineal

    ax.set_xlim(-3,3)
    ax.set_ylim(-6,6)
    ax.set_title("Cambio de Variable en 1D (y = 2x)")

    linea_original, = ax.plot([], [], 'b', label="Original")
    linea_transformada, = ax.plot([], [], 'r', label="Transformada")
    ax.legend()

    def update(frame):
        k = frame/100  
        y_interp = (1-k)*x + k*y
        linea_original.set_data(x, x)
        linea_transformada.set_data(x, y_interp)
        return linea_transformada,

    anim = FuncAnimation(fig, update, frames=100, interval=50)
    return anim_to_gif(anim)

# ===========================================================
#     ANIMACIÓN EN 2 DIMENSIONES
# ===========================================================
def animacion_2d():
    fig, ax = plt.subplots(figsize=(6,6))
    ax.set_xlim(-2,4)
    ax.set_ylim(-2,4)
    ax.set_aspect("equal")
    ax.set_title("Cambio de Variable en 2D – Deformación de Región")

    square = np.array([[0,0],[1,0],[1,1],[0,1],[0,0]])

    A = np.array([
        [1.5, 0.5],
        [0.2, 1.2]
    ])

    linea_original, = ax.plot([], [], 'b')
    linea_transformada, = ax.plot([], [], 'r')

    def update(frame):
        k = frame/100
        transformed = (1-k)*square + k*(square @ A.T)

        linea_original.set_data(square[:,0], square[:,1])
        linea_transformada.set_data(transformed[:,0], transformed[:,1])
        return linea_transformada,

    anim = FuncAnimation(fig, update, frames=100, interval=50)
    return anim_to_gif(anim)

# ===========================================================
#     ANIMACIÓN EN 3 DIMENSIONES
# ===========================================================
def animacion_3d():
    fig = plt.figure(figsize=(6,6))
    ax = fig.add_subplot(111, projection='3d')

    r = np.linspace(0,1,5)
    X, Y = np.meshgrid(r, r)
    Z = np.zeros_like(X)

    ax.set_xlim(0,2)
    ax.set_ylim(0,2)
    ax.set_zlim(0,2)
    ax.set_title("Cambio de Variable en 3D – Transformación de Volumen")

    A = np.array([
        [1.2, 0.3, 0.1],
        [0.1, 1.3, 0.4],
        [0.2, 0.1, 1.1]
    ])

    def update(frame):
        ax.cla()
        k = frame/100

        pts = np.vstack([X.ravel(), Y.ravel(), Z.ravel()]).T
        new_pts = (1-k)*pts + k*(pts @ A.T)

        ax.scatter(new_pts[:,0], new_pts[:,1], new_pts[:,2], s=20)

        ax.set_xlim(0,2)
        ax.set_ylim(0,2)
        ax.set_zlim(0,2)
        ax.set_title("Cambio de Variable en 3D – Transformación de Volumen")
        return ax,

    anim = FuncAnimation(fig, update, frames=100, interval=50)
    return anim_to_gif(anim)

# ===========================================================
#     PANEL DE SELECCIÓN
# ===========================================================
opcion = st.selectbox(
    "Selecciona dimensión:",
    ["1 dimensión", "2 dimensiones", "3 dimensiones"]
)

st.markdown("### 📘 Explicación del proceso:")
st.write("""
- El **Teorema de Cambio de Variable** describe cómo una transformación afecta medidas:
  - En **1D** → estira o comprime intervalos (derivada).
  - En **2D** → deforma áreas (determinante del Jacobiano).
  - En **3D** → deforma volúmenes (determinante del Jacobiano 3D).

La animación muestra cómo **la región original se deforma suavemente** mediante interpolación.
""")

if opcion == "1 dimensión":
    gif = animacion_1d()
    st.image(gif, caption="Animación del cambio de variable en 1D")

elif opcion == "2 dimensiones":
    gif = animacion_2d()
    st.image(gif, caption="Animación del cambio de variable en 2D")

elif opcion == "3 dimensiones":
    gif = animacion_3d()
    st.image(gif, caption="Animación del cambio de variable en 3D")
