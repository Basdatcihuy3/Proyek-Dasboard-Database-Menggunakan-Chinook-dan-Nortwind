import os
import streamlit as st
import plotly.express as px
from db_connection import run_query

st.set_page_config(page_title="Dashboard Chinook", page_icon="🎵", layout="wide")
DB_NAME = os.getenv("DB_NAME_1", "chinook")

st.title("🎵 Dashboard: Database 1 (Chinook)")
st.caption("Ringkasan analisis penjualan musik digital, performa genre, dan distribusi geografis pelanggan.")

# --- QUERY DATA DASAR ---
query_main = """
SELECT 
    i.InvoiceId,
    i.InvoiceDate,
    YEAR(i.InvoiceDate) AS Tahun,
    DATE_FORMAT(i.InvoiceDate, '%%Y-%%m') AS Bulan,
    c.CustomerId,
    c.Country AS Negara,
    g.Name AS Genre,
    il.UnitPrice * il.Quantity AS TotalItem
FROM invoice i
JOIN customer c ON i.CustomerId = c.CustomerId
JOIN invoiceline il ON i.InvoiceId = il.InvoiceId
JOIN track t ON il.TrackId = t.TrackId
JOIN genre g ON t.GenreId = g.GenreId
"""
df = run_query(DB_NAME, query_main)

# --- BAGIAN FILTER ---
col_f1, col_f2, col_f3 = st.columns([2, 2, 1])
with col_f1:
    list_tahun = ["Semua"] + sorted(df["Tahun"].unique().tolist())
    pilih_tahun = st.selectbox("Filter Tahun", list_tahun)
with col_f2:
    list_negara = ["Semua"] + sorted(df["Negara"].unique().tolist())
    pilih_negara = st.selectbox("Filter Negara", list_negara)
with col_f3:
    st.write("")
    st.write("")
    if st.button("🔄 Reset Filter", use_container_width=True):
        st.rerun()

# Terapkan Filter ke DataFrame
df_filtered = df.copy()
if pilih_tahun != "Semua":
    df_filtered = df_filtered[df_filtered["Tahun"] == pilih_tahun]
if pilih_negara != "Semua":
    df_filtered = df_filtered[df_filtered["Negara"] == pilih_negara]

st.markdown("---")

# --- 3 KPI UTAMA ---
total_pendapatan = df_filtered["TotalItem"].sum()
jumlah_transaksi = df_filtered["InvoiceId"].nunique()
jumlah_pelanggan = df_filtered["CustomerId"].nunique()

kpi1, kpi2, kpi3 = st.columns(3)
kpi1.metric("💰 Total Pendapatan", f"${total_pendapatan:,.2f}")
kpi2.metric("🧾 Jumlah Transaksi", f"{jumlah_transaksi:,} Invoice")
kpi3.metric("👥 Jumlah Pelanggan", f"{jumlah_pelanggan:,} Pelanggan")

st.markdown("---")

# --- 3 VISUALISASI UTAMA ---
chart1, chart2, chart3 = st.columns(3)

with chart1:
    df_genre = df_filtered.groupby("Genre", as_index=False)["TotalItem"].sum().sort_values(by="TotalItem", ascending=False).head(10)
    fig_bar = px.bar(df_genre, x="Genre", y="TotalItem", title="Top 10 Genre Terlaris ($)", labels={"TotalItem": "Pendapatan ($)"})
    st.plotly_chart(fig_bar, use_container_width=True)

with chart2:
    df_tren = df_filtered.groupby("Bulan", as_index=False)["TotalItem"].sum().sort_values("Bulan")
    fig_line = px.line(df_tren, x="Bulan", y="TotalItem", markers=True, title="Tren Pendapatan Bulanan ($)", labels={"TotalItem": "Pendapatan ($)"})
    st.plotly_chart(fig_line, use_container_width=True)

with chart3:
    df_negara = df_filtered.groupby("Negara", as_index=False)["TotalItem"].sum().sort_values(by="TotalItem", ascending=False).head(5)
    fig_pie = px.pie(df_negara, names="Negara", values="TotalItem", hole=0.4, title="Top 5 Kontribusi Negara")
    st.plotly_chart(fig_pie, use_container_width=True)

# --- TABEL HASIL & INSIGHT UTAMA ---
col_tbl, col_ins = st.columns([3, 2])

with col_tbl:
    st.subheader("📋 Tabel Hasil Analisis per Genre")
    tabel_ringkas = df_filtered.groupby("Genre", as_index=False).agg(
        Total_Transaksi=("InvoiceId", "nunique"),
        Total_Pendapatan=("TotalItem", "sum")
    ).sort_values(by="Total_Pendapatan", ascending=False)
    st.dataframe(tabel_ringkas, use_container_width=True, hide_index=True)

with col_ins:
    st.subheader("💡 Insight Utama")
    if not tabel_ringkas.empty:
        top_genre = tabel_ringkas.iloc[0]["Genre"]
        top_rev = tabel_ringkas.iloc[0]["Total_Pendapatan"]
        top_country = df_negara.iloc[0]["Negara"] if not df_negara.empty else "-"
        st.info(f"""
        * **Genre Dominan:** Kategori **{top_genre}** menyumbang pendapatan tertinggi sebesar **${top_rev:,.2f}**.
        * **Pasar Utama:** Negara **{top_country}** merupakan kontributor penjualan terbesar pada filter yang dipilih.
        * **Rekomendasi:** Fokuskan promosi dan penambahan katalog lagu pada genre **{top_genre}** untuk mempertahankan pertumbuhan pendapatan.
        """)
    else:
        st.warning("Tidak ada data untuk kombinasi filter ini.")