# app.py
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import os

# =========================
# CONFIGURACIÓN DE PÁGINA
# =========================
st.set_page_config(page_title="Dashboard", layout="wide")

# =========================
# CARGAR DATOS
# =========================
os.chdir(r'C:\Users\monti.UNITY12\OneDrive\Documentos\CienciaDatos')
dato = pd.read_json('archivos\\datos_JSON.json', orient='records', lines=True)

# =========================
# TÍTULO
# =========================
st.title("📊 Reporte de Empleados")
st.markdown("Análisis interactivo de información personal, laboral y de salud")

# =========================
# KPIs (Métricas rápidas)
# =========================
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("👥 Total de empleados", len(dato))
with col2:
    st.metric("💰 Salario promedio", f"${dato['Salario'].mean():,.0f}")
with col3:
    st.metric("🎂 Edad promedio", f"{dato['Edad'].mean():.1f} años")
with col4:
    st.metric("⚖️ IMC promedio", f"{dato['IMC'].mean():.1f}")

st.divider()

# =========================
# SIDEBAR DE FILTROS
# =========================
st.sidebar.header("⚙️ Filtros")
estado_sel = st.sidebar.multiselect("Estado", dato['Estado'].unique(), default=dato['Estado'].unique())
genero_sel = st.sidebar.multiselect("Género", dato['Genero'].unique(), default=dato['Genero'].unique())
profesion_sel = st.sidebar.multiselect("Profesión", dato['Profesion'].unique(), default=dato['Profesion'].unique())

# Aplicar filtros
df = dato[
    (dato['Estado'].isin(estado_sel)) &
    (dato['Genero'].isin(genero_sel)) &
    (dato['Profesion'].isin(profesion_sel))
]

# =========================
# TABLA FILTRADA
# =========================
st.subheader("📋 Datos filtrados")
st.dataframe(df)

# =========================
# VISUALIZACIONES
# =========================

col1, col2 = st.columns(2)

# Distribución por género
with col1:
    fig1 = px.pie(df, names="Genero", title="Distribución por Género", hole=0.4)
    st.plotly_chart(fig1, use_container_width=True)

# Estado laboral
with col2:
    fig2 = px.histogram(df, x="Estado", title="Distribución por Estado", color="Estado")
    st.plotly_chart(fig2, use_container_width=True)

# Salarios por profesión
st.subheader("💼 Salario por Profesión")
fig3 = px.box(df, x="Profesion", y="Salario", color="Genero", points="all",
              title="Distribución de Salarios por Profesión")
st.plotly_chart(fig3, use_container_width=True)

# Edad vs Salario
st.subheader("📈 Relación Edad vs Salario")
fig4 = px.scatter(df, x="Edad", y="Salario", color="Genero", size="IMC",
                  hover_data=["Nombre", "Apellido", "Profesion", "Puesto"])
st.plotly_chart(fig4, use_container_width=True)

# Histograma de IMC
st.subheader("⚖️ Distribución de IMC")
fig5 = px.histogram(df, x="IMC", nbins=10, title="Distribución del Índice de Masa Corporal")
st.plotly_chart(fig5, use_container_width=True)


