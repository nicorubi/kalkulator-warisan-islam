
import streamlit as st
from app import kalkulator_sederhana

st.set_page_config(
    page_title="Kalkulator Waris Islam",
    page_icon="⚖️",
    layout="centered"
)

st.title("⚖️ Kalkulator Waris Islam (Faraid)")
st.write(
    "Aplikasi pembelajaran untuk simulasi "
    "pembagian warisan Islam."
)

st.divider()

harta = st.number_input(
    "Harta warisan bersih (Rupiah)",
    min_value=0,
    value=100000000,
    step=1000000
)

jenis_kelamin = st.radio(
    "Jenis kelamin pewaris",
    ["Laki-laki", "Perempuan"]
)

if jenis_kelamin == "Laki-laki":
    pilihan_pasangan = ["Istri", "Tidak ada"]
else:
    pilihan_pasangan = ["Suami", "Tidak ada"]

pasangan = st.radio(
    "Pasangan yang masih hidup",
    pilihan_pasangan
)

ayah = st.checkbox("Ayah masih hidup")
ibu = st.checkbox("Ibu masih hidup")

anak_laki = st.number_input(
    "Jumlah anak laki-laki",
    min_value=0,
    step=1
)

anak_perempuan = st.number_input(
    "Jumlah anak perempuan",
    min_value=0,
    step=1
)

if st.button("Hitung Warisan", type="primary"):
    if harta <= 0:
        st.error("Harta warisan harus lebih dari nol.")
    else:
        hasil = kalkulator_sederhana(
            harta,
            jenis_kelamin,
            pasangan,
            ayah,
            ibu,
            anak_laki,
            anak_perempuan
        )

        st.subheader("Hasil Perhitungan")
        st.text(hasil)

st.divider()
st.caption(
    "Catatan: Hasil merupakan simulasi pembelajaran, "
    "bukan penetapan hukum waris."
)
