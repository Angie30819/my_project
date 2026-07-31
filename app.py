import pandas as pd
import plotly.express as px
import streamlit as st

# Leer los datos del archivo CSV
car_data = pd.read_csv('vehicles_us.csv')

# Encabezado principal de la aplicacion
st.header('Analisis de anuncios de venta de coches')

# Boton para el histograma
hist_button = st.button('Construir histograma')

if hist_button:
    st.write('Creacion de un histograma para el conjunto de datos de anuncios de venta de coches')
    fig_hist = px.histogram(car_data, x='odometer')
    st.plotly_chart(fig_hist, use_container_width=True)

# Boton para el grafico de dispersion
scatter_button = st.button('Construir grafico de dispersion')

if scatter_button:
    st.write('Creacion de un grafico de dispersion: anio del modelo vs. precio')
    fig_scatter = px.scatter(car_data, x='model_year', y='price')
    st.plotly_chart(fig_scatter, use_container_width=True)