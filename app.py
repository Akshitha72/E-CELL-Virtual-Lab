
import streamlit as st
import math

st.set_page_config(
    page_title="E-CELL Virtual Chemistry Lab",
    page_icon="🧪",
    layout="wide"
)

st.title("🧪 E-CELL VIRTUAL ELECTROCHEMISTRY LAB")
st.markdown("### Interactive Virtual Chemistry Laboratory")

st.write(
    "Welcome to E-CELL! Learn electrochemistry "
    "through interactive virtual experiments."
)

st.sidebar.title("Experiment Menu")

menu = st.sidebar.selectbox(
    "Select an experiment",
    [
        "Home",
        "Electrochemical Cell",
        "Nernst Equation",
        "pH Calculator",
        "About Us"
    ]
)

if menu == "Home":
    st.header("Welcome to E-CELL")
    st.image(
        "https://images.unsplash.com/photo-1532094349884-543bc11b234d?w=1000",
        use_container_width=True
    )
    st.write("""
    Explore chemistry with our virtual laboratory.

    **Available experiments:**
    - Electrochemical cells
    - Nernst equation
    - pH calculation
    """)

elif menu == "Electrochemical Cell":
    st.header("Electrochemical Cell")
    st.write("Study the working principle of a galvanic cell.")
    st.subheader("Daniell Cell")
    st.latex(r"Zn + Cu^{2+} \rightarrow Zn^{2+} + Cu")
    st.write("Anode: Zinc electrode")
    st.write("Cathode: Copper electrode")
    st.write("Electrons flow from zinc to copper.")

elif menu == "Nernst Equation":
    st.header("Nernst Equation Calculator")
    st.latex(r"E = E^0 - \frac{0.0591}{n}\log Q")

    e0 = st.number_input(
        "Standard cell potential (V)", value=1.10
    )
    n = st.number_input(
        "Number of electrons", min_value=1, value=2
    )
    q = st.number_input(
        "Reaction quotient (Q)",
        min_value=0.0001,
        value=1.0
    )

    if st.button("Calculate"):
        e = e0 - (0.0591 / n) * math.log10(q)
        st.success(f"Cell potential = {e:.4f} V")

elif menu == "pH Calculator":
    st.header("pH Calculator")

    concentration = st.number_input(
        "Hydrogen ion concentration (mol/L)",
        min_value=0.0000001,
        value=0.001,
        format="%.7f"
    )

    if st.button("Calculate pH"):
        ph = -math.log10(concentration)
        st.success(f"pH Value = {ph:.2f}")

elif menu == "About Us":
    st.header("About Our Project")
    st.write("Project: E-CELL Virtual Electrochemistry Lab")
    st.write("Department: CSE Cybersecurity")
    st.write("Institution: SRM Institute of Science and Technology")
    st.write("Developed by: Akshitha .A & Vishnupriya .T.S")

st.divider()
st.caption("E-CELL | Virtual Electrochemistry Laboratory | 2026")
