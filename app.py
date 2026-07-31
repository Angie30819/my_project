import pandas as pd
import plotly.express as px
import streamlit as st

# Leer los datos del archivo CSV
car_data = pd.read_csv('vehicles_us.csv')

# Encabezado principal de la aplicacion
st.header('Analisis de anuncios de venta de coches')

# Checkbox para el histograma
build_histogram = st.checkbox('Construir histograma')

if build_histogram:
    st.write('Creacion de un histograma para el conjunto de datos de anuncios de venta de coches')
    fig_hist = px.histogram(car_data, x='odometer')
    st.plotly_chart(fig_hist, use_container_width=True)

# Checkbox para el grafico de dispersion
build_scatter = st.checkbox('Construir grafico de dispersion')

if build_scatter:
    st.write('Creacion de un grafico de dispersion: anio del modelo vs. precio')
    fig_scatter = px.scatter(car_data, x='model_year', y='price')
    st.plotly_chart(fig_scatter, use_container_width=True)
