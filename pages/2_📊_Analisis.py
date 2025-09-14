import streamlit as st
import pandas as pd

st.title("📊 Análisis de Datos")

st.write("En esta sección puedes explorar y visualizar datos.")

# Dataset de ejemplo
ventas = {
    "poder": [234234, 789789769, 21312, 565565],
    "numero": [0, 2, 6, 9],
    "transformaciones": [1, 2, 0, 1],
    "muerto": ["si", "no", "no", "si"]
}

import pandas as pd
df = pd.DataFrame(ventas)

st.subheader("📑 Datos de Presupuesto Municipal")
st.dataframe(df)

# Cálculo de balance
df["poder"] = df["numero"] - df["transformaciones"]


st.success("Análisis básico generado correctamente.")