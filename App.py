
import streamlit as st

# Judul aplikasi
st.set_page_config(
    page_title="Pengecek Palindrom dan Anagram",
    page_icon="🔤",
    layout="centered"
)

st.title("🔤 Aplikasi Pengecek Kata")
st.subheader("Palindrom dan Anagram")

st.write(
    "Aplikasi ini digunakan untuk memeriksa "
    "apakah sebuah kata termasuk palindrom atau "
    "dua kata termasuk anagram."
)

st.divider()

# Fungsi membersihkan kata
def bersihkan_kata(kata):
    return ''.join(
        huruf.lower() for huruf in kata
        if huruf.isalnum()
    )

# Pengecekan Palindrom
st.header("1. Pengecek Palindrom")

kata = st.text_input(
    "Masukkan sebuah kata:",
    key="palindrom"
)

if st.button("Periksa Palindrom"):
    if kata.strip():
        hasil = bersihkan_kata(kata)

        if hasil == hasil[::-1]:
            st.success(f"'{kata}' adalah kata Palindrom!")
        else:
            st.error(f"'{kata}' bukan kata Palindrom.")
    else:
        st.warning("Silakan masukkan kata terlebih dahulu.")

st.divider()

# Pengecekan Anagram
st.header("2. Pengecek Anagram")

kata1 = st.text_input(
    "Masukkan kata pertama:",
    key="kata1"
)

kata2 = st.text_input(
    "Masukkan kata kedua:",
    key="kata2"
)

if st.button("Periksa Anagram"):
    if kata1.strip() and kata2.strip():
        hasil1 = bersihkan_kata(kata1)
        hasil2 = bersihkan_kata(kata2)

        if sorted(hasil1) == sorted(hasil2):
            st.success(
                f"'{kata1}' dan '{kata2}' adalah Anagram!"
            )
        else:
            st.error(
                f"'{kata1}' dan '{kata2}' bukan Anagram."
            )
    else:
        st.warning("Silakan masukkan kedua kata terlebih dahulu.")

st.divider()

st.caption("Dibuat menggunakan Python dan Streamlit.")
