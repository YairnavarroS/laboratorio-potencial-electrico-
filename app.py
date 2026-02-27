import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import plotly.graph_objects as go
import time

st.set_page_config(page_title="Laboratorio de Potencial", layout="wide")

k = 8.99e9

st.title("⚡ Laboratorio Interactivo de Potencial Eléctrico")
st.markdown("Modelo matemático:  V = kQ/r   |   U = q₀V")

# ================= SIDEBAR =================
st.sidebar.header("🔧 Parámetros")

Q_micro = st.sidebar.slider("Carga fija Q (μC)", -5.0, 5.0, 1.0, 0.1)
q0_nano = st.sidebar.slider("Carga de prueba q₀ (nC)", -5.0, 5.0, 1.0, 0.1)

Q = Q_micro * 1e-6
q0 = q0_nano * 1e-9

r1 = st.sidebar.slider("Distancia r₁ (m)", 0.5, 10.0, 2.0)
r2 = st.sidebar.slider("Distancia r₂ (m)", 0.5, 10.0, 5.0)

animar = st.sidebar.checkbox("🎬 Activar animación automática")
rotar_3d = st.sidebar.checkbox("🔄 Rotación automática 3D")

def V(r):
    return k * Q / r

# ================= PESTAÑAS =================
tab1, tab2, tab3, tab4 = st.tabs([
    "📊 Resultados",
    "📈 Gráficas",
    "🌍 Visualización 3D",
    "🧠 Analogía Montaña"
])

# ======================================================
# TAB 1 — RESULTADOS + ANIMACIÓN VISIBLE
# ======================================================
with tab1:

    placeholder = st.empty()

    if animar:
        for r_anim in np.linspace(0.5, 10, 80):

            r_current1 = r_anim
            r_current2 = 10 - r_anim

            V1 = V(r_current1)
            V2 = V(r_current2)
            deltaV = V1 - V2

            with placeholder.container():

                col1, col2 = st.columns(2)

                with col1:
                    st.metric("r₁", f"{r_current1:.2f} m")
                    st.metric("V(r₁)", f"{V1:.2e} V")

                with col2:
                    st.metric("r₂", f"{r_current2:.2f} m")
                    st.metric("V(r₂)", f"{V2:.2e} V")

                st.metric("ΔV", f"{deltaV:.2e} V")

                # Visual simple animado
                fig_anim, ax_anim = plt.subplots()
                ax_anim.scatter(0, 0, s=300, label="Q (fija)")
                ax_anim.scatter(r_current1, 0, s=100, color='red', label="r₁")
                ax_anim.scatter(r_current2, 0, s=100, color='blue', label="r₂")
                ax_anim.set_xlim(-11, 11)
                ax_anim.set_ylim(-2, 2)
                ax_anim.set_yticks([])
                ax_anim.set_title("Movimiento radial de las cargas")
                ax_anim.legend()
                st.pyplot(fig_anim)

            time.sleep(0.05)

    else:
        V1 = V(r1)
        V2 = V(r2)
        deltaV = V1 - V2

        col1, col2 = st.columns(2)

        with col1:
            st.metric("V(r₁)", f"{V1:.2e} V")

        with col2:
            st.metric("V(r₂)", f"{V2:.2e} V")

        st.metric("ΔV", f"{deltaV:.2e} V")

# ======================================================
# TAB 2 — GRÁFICAS
# ======================================================
with tab2:

    r_vals = np.linspace(0.5, 10, 400)
    V_vals = V(r_vals)

    fig1, ax1 = plt.subplots()
    ax1.plot(r_vals, V_vals)
    ax1.scatter(r1, V(r1), color='red', s=80)
    ax1.scatter(r2, V(r2), color='blue', s=80)
    ax1.set_xlabel("r (m)")
    ax1.set_ylabel("V (V)")
    ax1.set_title("Potencial vs Distancia")
    ax1.grid()
    st.pyplot(fig1)

# ======================================================
# TAB 3 — 3D MÁS LLAMATIVO
# ======================================================
with tab3:

    x = np.linspace(-5, 5, 120)
    y = np.linspace(-5, 5, 120)
    X, Y = np.meshgrid(x, y)
    R = np.sqrt(X**2 + Y**2)
    R[R == 0] = 0.5
    Z = V(R)

    fig3 = go.Figure()

    fig3.add_surface(
        z=Z,
        x=X,
        y=Y,
        colorscale="Plasma",
        showscale=True,
        opacity=0.9
    )

    fig3.update_layout(
        scene=dict(
            xaxis_title="X",
            yaxis_title="Y",
            zaxis_title="V",
            camera=dict(eye=dict(x=1.5, y=1.5, z=1))
        ),
        margin=dict(l=0, r=0, b=0, t=40)
    )

    if rotar_3d:
        fig3.update_layout(
            scene_camera_eye=dict(x=2, y=2, z=1.2)
        )

    st.plotly_chart(fig3, use_container_width=True)

# ======================================================
# TAB 4 — ANALOGÍA EXPLICADA PROFESIONALMENTE
# ======================================================
with tab4:

    st.subheader("Analogía Física: El Potencial como una Montaña Energética")

    st.markdown("""
### 🌄 Interpretación conceptual

Podemos interpretar el potencial eléctrico como un **paisaje energético**:

- Si la carga Q es positiva → genera una *montaña energética*.
- Si la carga Q es negativa → genera un *pozo energético*.
- La carga de prueba actúa como una pelota en ese paisaje.

### 🎯 ¿Qué significa esto físicamente?

En gravedad, una pelota en la cima de una montaña tiene mayor energía potencial.
De manera análoga:

• Cerca de la carga, el potencial eléctrico es grande.  
• A medida que nos alejamos, el potencial disminuye.  

La pendiente de esta montaña representa el **campo eléctrico**.

Es decir:
> El campo eléctrico es la "inclinación" del paisaje de potencial.

Esta analogía conecta la energía eléctrica con la energía gravitatoria,
facilitando la comprensión física del fenómeno.
""")

    x_simple = np.linspace(-10, 10, 400)
    V_simple = V(np.abs(x_simple) + 1)

    fig_simple, ax_simple = plt.subplots()
    ax_simple.plot(x_simple, V_simple)
    ax_simple.set_title("Representación tipo montaña")
    ax_simple.set_xlabel("Distancia")
    ax_simple.set_ylabel("Altura energética")
    ax_simple.grid()

    st.pyplot(fig_simple)
