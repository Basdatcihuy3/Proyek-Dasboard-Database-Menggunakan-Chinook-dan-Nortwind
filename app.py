import streamlit as st

st.set_page_config(
    page_title="Database Analytics Dashboard",
    page_icon="🚀",
    layout="wide"
)

st.title("🚀 Database Analytics Dashboard")
st.subheader("✨ Eksplorasi & Visualisasi Interaktif dari Dua Database Relasional")
st.markdown("---")

# --- INFORMASI KELOMPOK & DOSEN PENGAMPU ---
with st.container(border=True):
    st.markdown("### 👥 Identitas Tim Pengembang")
    info_col1, info_col2 = st.columns(2)
    
    with info_col1:
        st.write("🏷️ **Nama Kelompok:** Kelompok [1]")
        st.write("🎓 **Dosen Pengampu:** [Nur Insani S.Si.,M.Sc.,Ph.D dan Dr. Nur Hadi Warianto S.Si.,M.Eng]")
        
    with info_col2:
        st.write("🧑‍💻 **Anggota Kelompok:**")
        st.markdown("""
        1. **[Morayno Haryo Juno]** — `(NIM: 25031030095)`
        2. **[Nama Anggota 2]** — `(NIM: 12345678)`
        3. **[Nama Anggota 3]** — `(NIM: 12345678)`
        """)

st.markdown("---")

# --- KARTU DATABASE 1 & DATABASE 2 ---
col1, col2 = st.columns(2)

with col1:
    with st.container(border=True):
        st.markdown("### 🎧 Database 1: Chinook")
        st.write("🎼 **Domain:** Toko Media & Musik Digital")
        st.write("🗂️ **Struktur:** 11 Tabel Relasional (`Invoice`, `Track`, `Album`, `Artist`, `Genre`, `Customer`, dll.)")
        st.write("📈 **Fokus Analisis:** Melacak total pendapatan penjualan lagu, tren transaksi bulanan, performa genre musik terlaris, serta sebaran pelanggan global.")
        st.write("")
        if st.button("🎵 Jelajahi Dashboard Chinook ➜", use_container_width=True):
            st.switch_page("pages/1_Dashboard_Chinook.py")

with col2:
    with st.container(border=True):
        st.markdown("### 🚢 Database 2: Northwind")
        st.write("🛒 **Domain:** Perusahaan Perdagangan & Distribusi Produk")
        st.write("🗂️ **Struktur:** 13 Tabel Relasional (`SalesOrder`, `OrderDetail`, `Product`, `Category`, `Customer`, dll.)")
        st.write("📊 **Fokus Analisis:** Mengevaluasi total nilai pesanan, tren permintaan bulanan, kategori produk paling diminati, serta kontribusi pasar tiap negara.")
        st.write("")
        if st.button("📦 Jelajahi Dashboard Northwind ➜", use_container_width=True):
            st.switch_page("pages/2_Dashboard_Northwind.py")

st.markdown("---")
with st.container(border=True):
    st.markdown("### 💡 Tujuan & Arsitektur Proyek")
    st.write("""
    🛠️ **Integrasi Teknologi:** Menghubungkan basis data relasional **MySQL** dengan **Python** (`SQLAlchemy` & `Pandas`) untuk mengolah data secara langsung.  
    🖥️ **Visualisasi Interaktif:** Menyajikan metrik utama (KPI) dan grafik dinamis menggunakan **Streamlit** dan **Plotly**.  
    🧭 **Pengambilan Keputusan:** Membantu pengguna non-teknis memahami pola bisnis dan tren penjualan secara cepat dan akurat.
    """)