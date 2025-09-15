import streamlit as st
import pandas as pd

st.title("🚀 Análisis de Personas que Usan FastAPI")
st.write("Visualización de un dataset ficticio sobre adopción de FastAPI en distintos países y roles.")

# --- Dataset de ejemplo ---
data = {
    "País": ["Colombia", "México", "España", "Argentina", "Chile", "Perú"],
    "Usuarios": [1200, 950, 800, 600, 550, 400],
    "Rol Principal": ["Backend Dev", "Data Scientist", "Full Stack", "Backend Dev", "DevOps", "Data Engineer"],
    "Experiencia (años)": [3.2, 2.5, 4.0, 2.0, 3.5, 1.8],
    "Proyectos en Producción": [15, 10, 9, 7, 6, 4]
}
df = pd.DataFrame(data)

# --- Tabla general ---
st.subheader("📑 Datos de usuarios")
st.dataframe(df)

# --- Métricas rápidas ---
col1, col2, col3 = st.columns(3)
col1.metric("Total de usuarios", df["Usuarios"].sum())
col2.metric("Promedio de experiencia (años)", round(df["Experiencia (años)"].mean(), 2))
col3.metric("Promedio de proyectos", round(df["Proyectos en Producción"].mean(), 1))

# --- Gráfico de usuarios por país ---
st.subheader("🌎 Usuarios por país")
st.bar_chart(df.set_index("País")["Usuarios"])

# --- Gráfico de proyectos en producción por país ---
st.subheader("🛠️ Proyectos en Producción")
st.bar_chart(df.set_index("País")["Proyectos en Producción"])

# --- Filtro interactivo por rol ---
st.subheader("🔎 Filtrar por rol principal")
rol_seleccionado = st.multiselect(
    "Elige uno o varios roles",
    options=df["Rol Principal"].unique(),
    default=df["Rol Principal"].unique()
)
filtro = df[df["Rol Principal"].isin(rol_seleccionado)]
st.dataframe(filtro)

# --- Insight extra ---
if not filtro.empty:
    st.success(
        f"En el filtro actual hay **{filtro['Usuarios'].sum()} usuarios** "
        f"con un promedio de **{round(filtro['Experiencia (años)'].mean(), 2)} años de experiencia**."
    )
else:
    st.warning("No hay datos para el rol seleccionado.")
