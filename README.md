# Simulasi Interaktif Hukum Kekekalan Momentum Linier 1D Berbasis Koefisien Restitusi

Simulasi interaktif tumbukan satu dimensi (1D) berbasis Python dan **Streamlit** untuk memvisualisasikan Hukum Kekekalan Momentum Linier serta perubahan energi kinetik pada berbagai jenis tumbukan.

Proyek ini dibuat untuk memenuhi tugas mata kuliah Fisika Dasar I (Tema: **Momentum**) oleh **Kelompok 3**.

## Live Demo
Aplikasi dapat langsung diakses melalui browser tanpa instalasi pada tautan berikut:
**[https://simulasi-momentum-1d-fisika-dasar.streamlit.app/](https://simulasi-momentum-1d-fisika-dasar.streamlit.app/)**

## Anggota Kelompok 3
* Farel Aldiansyah
* Muhammad Rifat Naufal
* Andara Nurul Fatimah
* Huriyyah Adzka Hazimah
* Rahma Hanafi

## Fitur Utama
* **Input Parameter Interaktif:** Pengguna dapat mengatur massa ($m_1, m_2$), kecepatan awal ($v_1, v_2$), koefisien restitusi ($e$) dari rentang $0$ hingga $1$, serta durasi animasi melalui panel sidebar.
* **Klasifikasi Otomatis:** Program otomatis mendeteksi jenis tumbukan (*Lenting Sempurna*, *Lenting Sebagian*, atau *Tidak Lenting Sama Sekali*) berdasarkan nilai $e$.
* **Laporan Analitis Lengkap:** Menampilkan metrik energi kinetik awal, akhir, dan energi yang hilang, status awal gerak benda, serta tabel perbandingan kecepatan akhir, momentum awal/akhir, dan impuls ($\Delta p$).
* **Simulasi Visual 2D:** Animasi gerak benda pada lintasan tanpa gesekan lengkap dengan panah vektor kecepatan, pantulan dinding elastis, HUD data *real-time*, dan efek kilatan saat terjadi tumbukan.

## Cara Instalasi & Menjalankan Secara Lokal

1. **Clone repositori ini atau unduh file proyek:**
   ```bash
   git clone https://github.com/farelaldiansyah88-droid/simulasi-momentum-1d-fisika-dasar.git
   cd simulasi-momentum-1d-fisika-dasar
   ```

2. **Install library yang dibutuhkan:**
   Pastikan Python sudah terpasang di perangkat Anda, lalu jalankan perintah berikut di terminal:
   ```bash
   pip install -r requirements.txt
   ```

3. **Jalankan aplikasi Streamlit:**
   ```bash
   streamlit run app.py
   ```
   *(Browser akan otomatis membuka antarmuka simulasi di `http://localhost:8501`).*

## Cara Penggunaan
1. Buka tautan [Live Demo](https://simulasi-momentum-1d-fisika-dasar.streamlit.app/) atau jalankan secara lokal melalui Streamlit.
2. Pada panel **Parameter Fisik Sistem** di sebelah kiri, atur:
   * **Massa Benda A ($m_1$)** dan **Benda B ($m_2$)** dalam satuan $\text{kg}$ ($> 0$).
   * **Kecepatan Awal Benda A ($v_1$)** dan **Benda B ($v_2$)** dalam $\text{m/s}$ (gunakan nilai negatif `-` untuk arah ke kiri).
   * **Koefisien Restitusi ($e$)** pada rentang $0 \le e \le 1$.
   * **Durasi Animasi** dalam satuan detik.
3. Klik tombol **Jalankan Simulasi** untuk memulai animasi tumbukan dan melihat hasil perhitungan pada bagian **Laporan Analitis Tumbukan 1D**.

## Konsep Fisika yang Digunakan
Perhitungan kecepatan akhir setelah tumbukan menggunakan persamaan hukum kekekalan momentum linier dan koefisien restitusi:

$$v_1' = \frac{m_1 v_1 + m_2 v_2 - m_2 e (v_1 - v_2)}{m_1 + m_2}$$

$$v_2' = \frac{m_1 v_1 + m_2 v_2 + m_1 e (v_1 - v_2)}{m_1 + m_2}$$

## Struktur File
* `app.py` — Kode utama aplikasi web simulasi berbasis Streamlit, NumPy, dan Matplotlib.
* `requirements.txt` — Daftar dependensi library Python (`streamlit`, `numpy`, `matplotlib`).
* `README.md` — Dokumentasi proyek.
