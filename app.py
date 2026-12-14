import streamlit as st

x = st.slider('Selecciona un valor')
st.write(x, "El cuadrado es ", x * x)