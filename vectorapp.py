import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

# ==========================================
# Page configuration
# ==========================================

st.set_page_config(
    page_title="Interactive Vector Simulator",
    page_icon="📐",
    layout="wide"
)

st.title("📐 Interactive Vector Simulator")

st.markdown("""
This application allows you to visualize the addition of two vectors.

Enter the magnitude and angle of each vector. The graph and calculations
are updated automatically.
""")

# ==========================================
# Input
# ==========================================

colA, colB = st.columns(2)

with colA:

    st.subheader("🔵 Vector A")

    A = st.number_input(
        "Magnitude |A|",
        min_value=0.0,
        value=8.0,
        step=0.1,
        format="%.2f"
    )

    anguloA = st.number_input(
        "Angle θA (degrees)",
        min_value=0.0,
        max_value=360.0,
        value=30.0,
        step=1.0,
        format="%.1f"
    )


with colB:

    st.subheader("🟢 Vector B")

    B = st.number_input(
        "Magnitude |B|",
        min_value=0.0,
        value=6.0,
        step=0.1,
        format="%.2f"
    )

    anguloB = st.number_input(
        "Angle θB (degrees)",
        min_value=0.0,
        max_value=360.0,
        value=120.0,
        step=1.0,
        format="%.1f"
    )


# ==========================================
# Calculations
# ==========================================

Ax = A * np.cos(np.deg2rad(anguloA))
Ay = A * np.sin(np.deg2rad(anguloA))

Bx = B * np.cos(np.deg2rad(anguloB))
By = B * np.sin(np.deg2rad(anguloB))

Rx = Ax + Bx
Ry = Ay + By

R = np.sqrt(Rx**2 + Ry**2)

anguloR = np.degrees(np.arctan2(Ry, Rx))

if anguloR < 0:
    anguloR += 360


# ==========================================
# Layout
# ==========================================

left, right = st.columns([3,2])


# ==========================================
# Plot
# ==========================================

with left:

    limite = max(A, B, R, 1) + 2

    fig, ax = plt.subplots(figsize=(8,8))

    ax.set_xlim(-limite, limite)
    ax.set_ylim(-limite, limite)

    ax.set_aspect("equal")

    ax.grid(True, linestyle="--", alpha=0.4)

    ax.axhline(0, color="black")
    ax.axvline(0, color="black")


    # ===============================
    # Vector A
    # ===============================

    if A > 0:

        ax.quiver(
            0,0,
            Ax,Ay,
            angles='xy',
            scale_units='xy',
            scale=1,
            color='blue'
        )


    # ===============================
    # Vector B
    # ===============================

    if B > 0:

        ax.quiver(
            0,0,
            Bx,By,
            angles='xy',
            scale_units='xy',
            scale=1,
            color='green'
        )


    # ===============================
    # Resultant Vector
    # ===============================

    if R > 1e-8:

        ax.quiver(
            0,0,
            Rx,Ry,
            angles='xy',
            scale_units='xy',
            scale=1,
            color='red'
        )


    # ===============================
    # Projection lines
    # ===============================

    if A > 0:

        ax.plot(
            [Ax,Ax],
            [0,Ay],
            '--',
            color='blue',
            alpha=.4
        )

        ax.plot(
            [0,Ax],
            [Ay,Ay],
            '--',
            color='blue',
            alpha=.4
        )


    if B > 0:

        ax.plot(
            [Bx,Bx],
            [0,By],
            '--',
            color='green',
            alpha=.4
        )

        ax.plot(
            [0,Bx],
            [By,By],
            '--',
            color='green',
            alpha=.4
        )


    if R > 1e-8:

        ax.plot(
            [Rx,Rx],
            [0,Ry],
            '--',
            color='red',
            alpha=.4
        )

        ax.plot(
            [0,Rx],
            [Ry,Ry],
            '--',
            color='red',
            alpha=.4
        )


    # ===============================
    # Labels
    # ===============================

    if A > 0:

        ax.text(
            Ax,Ay,
            "  A",
            fontsize=13,
            color='blue'
        )

        ax.text(
            Ax,
            Ay-0.8,
            f"({Ax:.1f},{Ay:.1f})",
            color='blue'
        )


    if B > 0:

        ax.text(
            Bx,By,
            "  B",
            fontsize=13,
            color='green'
        )

        ax.text(
            Bx,
            By-0.8,
            f"({Bx:.1f},{By:.1f})",
            color='green'
        )


    if R > 1e-8:

        ax.text(
            Rx,Ry,
            "  R",
            fontsize=13,
            color='red'
        )

        ax.text(
            Rx,
            Ry-0.8,
            f"({Rx:.1f},{Ry:.1f})",
            color='red'
        )


    ax.set_xlabel("x")
    ax.set_ylabel("y")

    ax.set_title("Vector Addition")

    st.pyplot(fig)



# ==========================================
# Results
# ==========================================

with right:

    st.subheader("Results")


    c1,c2 = st.columns(2)

    c1.metric("Ax", f"{Ax:.2f}")
    c2.metric("Ay", f"{Ay:.2f}")

    c1.metric("Bx", f"{Bx:.2f}")
    c2.metric("By", f"{By:.2f}")


    st.divider()


    c1.metric("Rx", f"{Rx:.2f}")
    c2.metric("Ry", f"{Ry:.2f}")


    st.metric(
        "Magnitude |R|",
        f"{R:.2f}"
    )


    st.metric(
        "Angle θR",
        f"{anguloR:.1f}°"
    )


    st.divider()


    st.subheader("Step-by-Step Calculation")


    st.latex(
        fr"A_x={A:.2f}\cos({anguloA:.1f}^\circ)={Ax:.2f}"
    )

    st.latex(
        fr"A_y={A:.2f}\sin({anguloA:.1f}^\circ)={Ay:.2f}"
    )

    st.latex(
        fr"B_x={B:.2f}\cos({anguloB:.1f}^\circ)={Bx:.2f}"
    )

    st.latex(
        fr"B_y={B:.2f}\sin({anguloB:.1f}^\circ)={By:.2f}"
    )

    st.latex(
        fr"R_x={Ax:.2f}+{Bx:.2f}={Rx:.2f}"
    )

    st.latex(
        fr"R_y={Ay:.2f}+{By:.2f}={Ry:.2f}"
    )

    st.latex(
        fr"R=\sqrt{{({Rx:.2f})^2+({Ry:.2f})^2}}={R:.2f}"
    )



# ==========================================
# Equations
# ==========================================

st.divider()

st.header("Equations")


eq1,eq2 = st.columns(2)


with eq1:

    st.latex(r"A_x=A\cos\theta")
    st.latex(r"A_y=A\sin\theta")
    st.latex(r"B_x=B\cos\theta")
    st.latex(r"B_y=B\sin\theta")


with eq2:

    st.latex(r"R_x=A_x+B_x")
    st.latex(r"R_y=A_y+B_y")
    st.latex(r"R=\sqrt{R_x^2+R_y^2}")
    st.latex(r"\theta=\tan^{-1}\left(\frac{R_y}{R_x}\right)")