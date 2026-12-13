# Proyek Dashboard Database (Chinook & Northwind)

Aplikasi dashboard interaktif berbasis web menggunakan **Python**, **Streamlit**, dan **Plotly** yang terhubung ke dua database relasional MySQL (**Chinook** dan **Northwind**) untuk menganalisis performa penjualan, tren transaksi, dan distribusi pelanggan.

## Fitur Utama

### 1. Dashboard Database Chinook (Penjualan Musik Digital)
* **Filter Interaktif:** Filter dinamis berdasarkan **Tahun** dan **Negara** dilengkapi tombol *Reset Filter*.
* **3 Metrik KPI Utama:** Total Pendapatan (`$`), Jumlah Transaksi (*Invoice*), dan Jumlah Pelanggan.
* **Visualisasi Data (Plotly):**
  * **Bar Chart:** Top 10 Genre Musik Terlaris (`$`).
  * **Line Chart:** Tren Pendapatan Bulanan (`$`).
  * **Donut/Pie Chart:** Top 5 Kontribusi Penjualan per Negara.
* **Tabel & Insight Otomatis:** Tabel ringkasan total transaksi dan pendapatan per genre beserta rekomendasi bisnis otomatis berdasarkan filter yang dipilih.

### 2. Dashboard Database Northwind (Penjualan Produk & Distribusi)
* **Filter Interaktif:** Filter dinamis berdasarkan **Tahun Pesanan** dan **Negara** dilengkapi tombol *Reset Filter*.
* **3 Metrik KPI Utama:** Total Penjualan bersih setelah diskon (`$`), Total Pesanan (*Order*), dan Jumlah Pelanggan.
* **Visualisasi Data (Plotly):**
  * **Bar Chart:** Perbandingan Penjualan per Kategori Produk (`$`).
  * **Line Chart:** Tren Pesanan Bulanan (`$`).
  * **Donut/Pie Chart:** Top 5 Penjualan per Negara.
* **Tabel & Insight Otomatis:** Tabel Top 10 Produk Terlaris lengkap dengan jumlah order dan nilai penjualan, disertai insight kategori unggulan dan pasar utama.

## Struktur Proyek
* `app.py` — Halaman utama aplikasi Streamlit
* `db_connection.py` — Modul koneksi dan eksekusi query ke database MySQL
* `pages/` — Halaman multi-dashboard (`1_Dashboard_Chinook.py` & `2_Dashboard_Northwind.py`)
* `database/` — File SQL (`Chinook_MySQL.sql`, `northwind1.sql`) dan dokumentasi proyek
* `.env.example` — Contoh konfigurasi variabel environment database
* `requirements.txt` — Daftar pustaka (*library*) Python yang dibutuhkan

## Cara Menjalankan Proyek

1. **Impor Database ke MySQL**
   * Buka **phpMyAdmin** atau klien MySQL lainnya.
   * Buat dua database baru (misalnya `chinook` dan `northwind`), lalu impor masing-masing file `.sql` ke dalamnya.

2. **Konfigurasi Environment**
   * Salin file `.env.example` dan ubah namanya menjadi `.env`.
   * Sesuaikan konfigurasi koneksi MySQL Anda:
     ```env
     DB_HOST=localhost
     DB_PORT=3306
     DB_USER=root
     DB_PASSWORD=password_mysql_anda
     DB_NAME_1=chinook
     DB_NAME_2=northwind
     ```

3. **Instal Dependensi**
   ```bash
   pip install -r requirements.txt