# -*- coding: utf-8 -*-
"""
Editor de Spyder

Este es un archivo temporal.
"""

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt



st.write("Hello World")
st.text_input("Favourite Movie?")

opciones = ["Acción", "Comedia", "Drama", "Terror"]

seleccion = st.selectbox("Elige un género:", opciones)

st.write("Seleccionaste:", seleccion)

st.write("## Titulo con dos numerales")

data = pd.read_excel("Peliculas.xlsx", sheet_name="Usuarios")
st.write(data.head())

# Grafico 1
# Contar valores de la columna sex
sex_counts = data["sex"].value_counts()

# Crear gráfico de pie
fig, ax = plt.subplots()
ax.pie(sex_counts, labels=sex_counts.index, autopct="%1.1f%%")
ax.set_title("Distribución por sexo")

# Mostrar en Streamlit
st.pyplot(fig)
