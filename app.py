import streamlit as st
import pandas as pd
from collections import Counter

# Judul aplikasi
st.set_page_config(
    page_title="Sistem Cerdas Rekomendasi Makanan",
    page_icon="🍽️",
    layout="centered"
)

st.title("🍽️ Sistem Cerdas Rekomendasi Menu Makanan")
st.write("Aplikasi rekomendasi makanan menggunakan metode Learning (Pembelajaran).")

st.divider()

# Data awal pembelajaran
if "data_makanan" not in st.session_state:
    st.session_state.data_makanan = [
        "Nasi Goreng",
        "Ayam Geprek",
        "Nasi Goreng",
        "Mie Goreng",
        "Nasi Goreng",
        "Ayam Geprek"
    ]

# Input makanan
st.subheader("1. Masukkan Pilihan Makanan")
pilihan = st.selectbox(
    "Pilih makanan yang kamu sukai:",
    ["Nasi Goreng", "Ayam Geprek", "Mie Goreng",
     "Bakso", "Soto Ayam", "Rendang", "Sate Ayam"]
)

if st.button("Simpan Pilihan"):
    st.session_state.data_makanan.append(pilihan)
    st.success("Pilihan makanan berhasil dipelajari oleh sistem!")

st.divider()

# Proses Learning
st.subheader("2. Hasil Pembelajaran AI")

data = st.session_state.data_makanan
jumlah = Counter(data)

hasil = pd.DataFrame(
    jumlah.items(),
    columns=["Nama Makanan", "Jumlah Dipilih"]
)

hasil = hasil.sort_values(
    by="Jumlah Dipilih",
    ascending=False
).reset_index(drop=True)

st.write("Berikut data makanan yang telah dipelajari sistem:")
st.dataframe(hasil, use_container_width=True)

# Rekomendasi makanan
st.divider()
st.subheader("3. Rekomendasi Menu")

makanan_teratas = hasil.iloc[0]["Nama Makanan"]
frekuensi = hasil.iloc[0]["Jumlah Dipilih"]

st.success(
    f"Rekomendasi makanan untuk kamu adalah: {makanan_teratas}"
)

st.write(
    f"Makanan tersebut dipilih sebanyak {frekuensi} kali."
)

# Grafik pembelajaran
st.subheader("4. Grafik Kebiasaan Pengguna")

st.bar_chart(
    hasil.set_index("Nama Makanan")
)

# Riwayat data
st.divider()
st.subheader("5. Riwayat Pilihan Makanan")

for nomor, makanan in enumerate(data, start=1):
    st.write(f"{nomor}. {makanan}")

# Tombol reset
if st.button("Reset Data Pembelajaran"):
    st.session_state.data_makanan = []
    st.rerun()
