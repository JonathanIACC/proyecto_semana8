import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np
import os  # <-- Agregado para manejar rutas correctamente
from datetime import datetime

st.set_page_config(page_title="Dashboard AquaLimpia", layout="wide")
st.title("  Dashboard Exploratorio - AquaLimpia S.A.")

@st.cache_data
def cargar_datos():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    ruta_relativa = os.path.join(script_dir, '..', 'data', 'dataset_set_A_aguas_residuales.xlsx')
    
    df = pd.read_excel(ruta_relativa)
    df['fecha_registro'] = pd.to_datetime(df['fecha_registro'])
    
    # Calcular eficiencia DBO
    df['eficiencia_DBO_%'] = np.where(
        df['DBO_entrada_mg_L'] > 0,
        ((df['DBO_entrada_mg_L'] - df['DBO_salida_mg_L']) / df['DBO_entrada_mg_L']) * 100,
        np.nan
    )
    return df

df = cargar_datos()

# Sidebar - Filtros
st.sidebar.header("  Filtros")

plantas = st.sidebar.multiselect(
    "Seleccionar Planta(s)",
    options=df['planta'].unique(),
    default=df['planta'].unique()
)

f_min = df['fecha_registro'].min().date()
f_max = df['fecha_registro'].max().date()

fecha_rango = st.sidebar.slider(
    "Rango de Fechas",
    min_value=f_min,
    max_value=f_max,
    value=(f_min, f_max)
)

df_filtrado = df[
    (df['planta'].isin(plantas)) & 
    (df['fecha_registro'].dt.date >= fecha_rango[0]) & 
    (df['fecha_registro'].dt.date <= fecha_rango[1])
]

# KPIs
c1, c2, c3, c4 = st.columns(4)
c1.metric("Cumplimiento", f"{df_filtrado['cumplimiento_norma'].mean():.1%}")
c2.metric("Eficiencia DBO", f"{df_filtrado['eficiencia_DBO_%'].mean():.1f}%")
c3.metric("Energía (kWh)", f"{df_filtrado['energia_aeracion_kWh'].mean():.0f}")
c4.metric("Lodos (kg/d)", f"{df_filtrado['lodos_generados_kg_d'].mean():.0f}")

# Gráficos
col1, col2 = st.columns(2)
with col1:
    fig1 = px.bar(df_filtrado.groupby('planta')['cumplimiento_norma'].mean().reset_index(),
                  x='planta', y='cumplimiento_norma', title="Cumplimiento por Planta")
    fig1.update_yaxes(tickformat=".0%")
    st.plotly_chart(fig1, use_container_width=True)

with col2:
    fig2 = px.line(df_filtrado.sort_values('fecha_registro'), x='fecha_registro', y='eficiencia_DBO_%',
                   color='planta', title="Evolución de Eficiencia")
    st.plotly_chart(fig2, use_container_width=True)

col3, col4 = st.columns(2)
with col3:
    fig3 = px.scatter(df_filtrado, x='energia_aeracion_kWh', y='eficiencia_DBO_%', color='planta',
                      title="Energía vs Eficiencia")
    st.plotly_chart(fig3, use_container_width=True)

with col4:
    fig4 = px.box(df_filtrado, x='planta', y='lodos_generados_kg_d', title="Distribución de Lodos")
    st.plotly_chart(fig4, use_container_width=True)





