import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from io import BytesIO
from PIL import Image

st.set_page_config(page_title="Cambio de Variable - Animación", layout="wide")

st.title("🎞️ Interpretación Geométrica del Teorema de Cambio de Variable")
st.write("Explora cómo se transforma una región bajo un cambio de variable en 1D, 2D y 3D.")

# ===========================================================
#   FUNCIÓN PARA CONVERTIR ANIMACIONES A GIF (solo 1D y 2D)
# ===========================================================
def anim_to_gif(anim, dpi=80):
    buffer = BytesIO()
    anim.save(buffer, writer="pillow", dpi=dpi)
    buffer.seek(0)
    return buffer


# ===========================================================
#   ANIMACIÓN 1D (FUNCIONA COMO GIF)
# ===========================================================
def animacion_1d():
    fig, ax = plt.subplots(figsize=(6,3))
    x = np.linspace(-3,3,400)
    y = 2*x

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
#   ANIMACIÓN 2D (FUNCIONA COMO GIF)
# ===========================================================
def animacion_2d():
    fig, ax = plt.subplots(figsize=(6,6))
    ax.set_xlim(-2,4)
    ax.set_ylim(-2,4)
    ax.set_aspect("equal")
    ax.set_title("Cambio de Variable en 2D – Deformación del Área")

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
#   ANIMACIÓN 3D (NO GIF — STREAMLIT CLOUD FRIENDLY)
# ===========================================================
def animacion_3d():
    frames = []
    r = np.linspace(0,1,5)
    X, Y = np.meshgrid(r, r)
    Z = np.zeros_like(X)

    A = np.array([
        [1.2, 0.3, 0.1],
        [0.1, 1.3, 0.4],
        [0.2, 0.1, 1.1]
    ])

    for frame in range(50):
        fig = plt.figure(figsize=(5,5))
        ax = fig.add_subplot(111, projection="3d")

        k = frame / 49
        pts = np.vstack([X.ravel(), Y.ravel(), Z.ravel()]).T
        new_pts = (1-k)*pts + k*(pts @ A.T)

        ax.scatter(new_pts[:,0], new_pts[:,1], new_pts[:,2], s=30)

        ax.set_xlim(0,2)
        ax.set_ylim(0,2)
        ax.set_zlim(0,2)
        ax.set_title("Cambio de Variable en 3D – Deformación del Volumen")

        buf = BytesIO()
        plt.savefig(buf, format="png")
        buf.seek(0)
        frames.append(buf.getvalue())
        plt.close(fig)

    return frames


# ===========================================================
#   INTERFAZ DE STREAMLIT
# ===========================================================
opcion = st.selectbox(
    "Selecciona una dimensión:",
    ["1 dimensión", "2 dimensiones", "3 dimensiones"]
)

st.markdown("### 📘 Explicación del proceso")
st.write("""
El **Teorema de Cambio de Variable** describe cómo una transformación afecta medidas geométricas:

- **1D:** Estiramiento/comprensión de intervalos (derivada).
- **2D:** Deformación de áreas (determinante del Jacobiano).
- **3D:** Deformación de volúmenes (determinante del Jacobiano 3D).

Las animaciones muestran cómo una región se transforma suavemente mediante interpolación.
""")

# Mostrar animación seleccionada
if opcion == "1 dimensión":
    gif = animacion_1d()
    st.image(gif, caption="Animación del cambio de variable en 1D")

elif opcion == "2 dimensiones":
    gif = animacion_2d()
    st.image(gif, caption="Animación del cambio de variable en 2D")

elif opcion == "3 dimensiones":
    frames = animacion_3d()
    idx = st.slider("Mover animación 3D", 0, len(frames)-1, 0)
    st.image(frames[idx], caption="Transformación 3D")


