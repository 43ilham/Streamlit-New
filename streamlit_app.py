import streamlit as st
import pandas as pd

# ======================
# TITLE
# ======================
st.title("Tugas Pertemuan 12 - Web Streamlit")

# ======================
# HEADER
# ======================
st.header("Dashboard Penjualan Produk")

# ======================
# SUBHEADER
# ======================
st.subheader("Laporan Penjualan Bulanan")

# ======================
# CAPTION
# ======================
st.caption("Ini aplikasi Streamlit untuk visualisasi data penjualan")

# ======================
# TEXT / PARAGRAF
# ======================
st.write("""
Aplikasi ini menampilkan data penjualan beberapa produk dalam satu bulan.
Data disajikan dalam bentuk tabel dan grafik agar lebih mudah dipahami.
""")

# ======================
# CODE (Potongan Kode)
# ======================
st.subheader("contoh Potongan Kode")
st.code("""
data = {
    "Produk": ["Laptop", "Printer", "Mouse", "Keyboard"],
    "Jumlah Terjual": [120, 40, 100, 150]
}
""", language="python")

# ======================
# DATA DISPLAY - TABEL / DATAFRAME
# ======================
st.subheader("Tabel Penjualan Produk")

data = {
    "Produk": ["Laptop", "Printer", "Mouse", "Keyboard"],
    "Jumlah Terjual": [120, 40, 100, 150]
}

df = pd.DataFrame(data)
st.dataframe(df)

# ======================
# DATA DISPLAY - CHART
# ======================
st.subheader("Grafik Penjualan Produk")

st.bar_chart(
    df.set_index("Produk")
)
