import os
import streamlit as st
import plotly.express as px
from db_connection import run_query

st.set_page_config(page_title="Dashboard Northwind", page_icon="📦", layout="wide")
DB_NAME = os.getenv("DB_NAME_2", "northwind")

st.title("📦 Dashboard: Database 2 (Northwind)")
st.caption("Ringkasan analisis penjualan produk, kategori barang, dan distribusi pelanggan.")

# --- QUERY DATA DASAR NORTHWIND ---
query_main = """
SELECT 
    o.orderId AS OrderID,
    o.orderDate AS OrderDate,
    YEAR(o.orderDate) AS Tahun,
    DATE_FORMAT(o.orderDate, '%%Y-%%m') AS Bulan,
    c.custId AS CustomerID,
    c.country AS Negara,
    cat.categoryName AS Kategori,
    p.productName AS Produk,
    (od.unitPrice * od.quantity * (1 - od.discount)) AS TotalPenjualan
FROM salesorder o
JOIN customer c ON o.custId = c.custId
JOIN orderdetail od ON o.orderId = od.orderId
JOIN product p ON od.productId = p.productId
JOIN category cat ON p.categoryId = cat.categoryId
"""

df = run_query(DB_NAME, query_main)

# --- BAGIAN FILTER ---
col_f1, col_f2, col_f3 = st.columns([2, 2, 1])
with col_f1:
    list_tahun = ["Semua"] + sorted(df["Tahun"].dropna().unique().tolist())
    pilih_tahun = st.selectbox("Filter Tahun Pesanan", list_tahun)
with col_f2:
    list_negara = ["Semua"] + sorted(df["Negara"].dropna().unique().tolist())
    pilih_negara = st.selectbox("Filter Negara", list_negara)
with col_f3:
    st.write("")
    st.write("")
    if st.button("🔄 Reset Filter", use_container_width=True):
        st.rerun()

df_filtered = df.copy()
if pilih_tahun != "Semua":
    df_filtered = df_filtered[df_filtered["Tahun"] == pilih_tahun]
if pilih_negara != "Semua":
    df_filtered = df_filtered[df_filtered["Negara"] == pilih_negara]

st.markdown("---")

# --- 3 KPI UTAMA ---
total_penjualan = df_filtered["TotalPenjualan"].sum()
jumlah_pesanan = df_filtered["OrderID"].nunique()
total_pelanggan = df_filtered["CustomerID"].nunique()

kpi1, kpi2, kpi3 = st.columns(3)
kpi1.metric("💰 Total Penjualan", f"${total_penjualan:,.2f}")
kpi2.metric("📦 Total Pesanan", f"{jumlah_pesanan:,} Order")
kpi3.metric("🏢 Jumlah Pelanggan", f"{total_pelanggan:,} Pelanggan")

st.markdown("---")

# --- 3 VISUALISASI UTAMA ---
chart1, chart2, chart3 = st.columns(3)

with chart1:
    df_kat = df_filtered.groupby("Kategori", as_index=False)["TotalPenjualan"].sum().sort_values(by="TotalPenjualan", ascending=False)
    fig_bar = px.bar(df_kat, x="Kategori", y="TotalPenjualan", title="Penjualan per Kategori ($)", labels={"TotalPenjualan": "Penjualan ($)"})
    st.plotly_chart(fig_bar, use_container_width=True)

with chart2:
    df_tren = df_filtered.groupby("Bulan", as_index=False)["TotalPenjualan"].sum().sort_values("Bulan")
    fig_line = px.line(df_tren, x="Bulan", y="TotalPenjualan", markers=True, title="Tren Pesanan Bulanan ($)", labels={"TotalPenjualan": "Penjualan ($)"})
    st.plotly_chart(fig_line, use_container_width=True)

with chart3:
    df_negara = df_filtered.groupby("Negara", as_index=False)["TotalPenjualan"].sum().sort_values(by="TotalPenjualan", ascending=False).head(5)
    fig_pie = px.pie(df_negara, names="Negara", values="TotalPenjualan", hole=0.4, title="Top 5 Penjualan per Negara")
    st.plotly_chart(fig_pie, use_container_width=True)

# --- TABEL HASIL & INSIGHT UTAMA ---
col_tbl, col_ins = st.columns([3, 2])

with col_tbl:
    st.subheader("📋 Top 10 Produk Terlaris")
    tabel_produk = df_filtered.groupby(["Produk", "Kategori"], as_index=False).agg(
        Jumlah_Order=("OrderID", "nunique"),
        Total_Penjualan=("TotalPenjualan", "sum")
    ).sort_values(by="Total_Penjualan", ascending=False).head(10)
    st.dataframe(tabel_produk, use_container_width=True, hide_index=True)

with col_ins:
    st.subheader("💡 Insight Utama")
    if not df_kat.empty:
        top_kat = df_kat.iloc[0]["Kategori"]
        top_sales = df_kat.iloc[0]["TotalPenjualan"]
        top_country = df_negara.iloc[0]["Negara"] if not df_negara.empty else "-"
        st.info(f"""
        * **Kategori Unggulan:** Kategori **{top_kat}** menyumbang penjualan tertinggi senilai **${top_sales:,.2f}**.
        * **Pelanggan Utama:** Negara **{top_country}** mendominasi nilai transaksi pada filter yang dipilih.
        * **Rekomendasi:** Pertahankan ketersediaan stok pada kategori **{top_kat}** dan tingkatkan penawaran paket ke pelanggan di **{top_country}**.
        """)
    else:
        st.warning("Tidak ada data untuk kombinasi filter ini.")