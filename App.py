import streamlit as st

st.title("Aplikasi Konversi Suhu")

suhu = st.number_input("Masukkan suhu")

satuan = st.selectbox(
    "Pilih satuan",
    ["Celcius", "Fahrenheit", "Kelvin", "Reamur"]
)

st.write("Suhu yang dimasukkan:", suhu, satuan)
