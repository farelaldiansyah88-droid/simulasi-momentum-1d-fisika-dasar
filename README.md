# Simulasi Interaktif Hukum Kekekalan Momentum Linier 1D Berbasis Koefisien Restitusi

Simulasi interaktif tumbukan satu dimensi (1D) berbasis Python untuk memvisualisasikan Hukum Kekekalan Momentum Linier dan perubahan energi kinetik pada berbagai jenis tumbukan.

Proyek ini dibuat untuk memenuhi tugas mata kuliah Fisika Dasar I (Tema: **Momentum**) oleh **Kelompok 3**.

## Anggota Kelompok 3
* Farel Aldiansyah (2610931002)
* Muhammad Rifat Naufal (2610933007)
* Andara Nurul Fatimah (2610932045)
* Huriyyah Adzka Hazimah (2610933023)
* Rahma Hanafi (2610937001)

## Struktur File Proyek
* `simulasi-tumbukan-1d.py` — Program utama simulasi & laporan analitis terminal.
* `requirements_python.txt` — Daftar library Python yang dibutuhkan.
* `README.md` — Dokumentasi proyek.

## Fitur Utama
* **Input Parameter Bebas & Validasi Otomatis:** Pengguna dapat menentukan massa ($m_1, m_2 > 0$), kecepatan awal ($v_1, v_2$), serta koefisien restitusi ($e$) dari rentang $0$ hingga $1$. Mendukung format desimal titik (`.`) maupun koma (`,`), serta dilengkapi validasi terhadap input tidak valid, *NaN*, atau tak hingga.
* **Klasifikasi Otomatis:** Program otomatis mendeteksi jenis tumbukan berdasarkan nilai $e$:
  * **Lenting Sempurna** ($e = 1$)
  * **Lenting Sebagian** ($0 < e < 1$)
  * **Tidak Lenting Sama Sekali** ($e = 0$)
* **Laporan Analitis Terminal:** Menampilkan tabel perbandingan massa, kecepatan awal/akhir, momentum awal/akhir, impuls ($\Delta p$), selisih momentum total ($|p_{\text{akhir}} - p_{\text{awal}}|$), energi kinetik awal/akhir, serta persentase energi kinetik yang hilang. Program juga mendeteksi kondisi awal apakah benda langsung saling mendekat ($v_1 > v_2$).
* **Simulasi Visual 2D Interaktif (Matplotlib):** Animasi 60 FPS pada lintasan tanpa gesekan dengan ukuran benda proporsional terhadap akar pangkat tiga massanya, lengkap dengan panah vektor kecepatan dinamis, pantulan dinding elastis, tampilan HUD *real-time* (waktu, $v_1$, $v_2$, dan $p_{\text{total}}$), serta efek visual kilatan saat terjadi kontak tumbukan.

## Kebutuhan Sistem
* Python 3.x
* `numpy >= 1.24.0`
* `matplotlib >= 3.7.0`

## Cara Instalasi & Menjalankan Program

1. **Clone repositori ini atau unduh file proyek:**
   ```bash
   git clone https://github.com/farelaldiansyah88-droid/simulasi-tumbukan-1d-fisika-dasar.git
   cd simulasi-tumbukan-1d-fisika-dasar
   ```

2. **Install library yang dibutuhkan:**
   Pastikan Python sudah terpasang di perangkat Anda, lalu jalankan perintah berikut di terminal:
   ```bash
   pip install -r requirements_python.txt
   ```

3. **Jalankan simulasi:**
   ```bash
   python simulasi-tumbukan-1d.py
   ```
   *(Catatan: Sesuaikan nama file `.py` jika Anda mengubahnya).*

## Cara Penggunaan
Setelah program dijalankan, masukkan angka parameter yang diminta pada terminal (gunakan titik `.` atau koma `,` untuk bilangan desimal):
1. Masukkan massa Benda A dan Benda B dalam satuan $\text{kg}$ (harus lebih besar dari $0$).
2. Masukkan kecepatan awal masing-masing benda dalam $\text{m/s}$ (gunakan tanda negatif `-` jika benda bergerak ke arah kiri).
3. Masukkan nilai koefisien restitusi $e$ ($0 \le e \le 1$).
4. Tekan **Enter** untuk melihat hasil perhitungan di terminal sekaligus memunculkan jendela animasi simulasi.

## Konsep Fisika yang Digunakan
Perhitungan kecepatan akhir setelah tumbukan menggunakan persamaan Hukum Kekekalan Momentum Linier dan koefisien restitusi:

$$v_1' = \frac{m_1 v_1 + m_2 v_2 - m_2 e (v_1 - v_2)}{m_1 + m_2}$$

$$v_2' = \frac{m_1 v_1 + m_2 v_2 + m_1 e (v_1 - v_2)}{m_1 + m_2}$$

Besaran lain yang dihitung oleh program:
* **Momentum Linier:** $p = m \cdot v$
* **Impuls:** $\Delta p = p_{\text{akhir}} - p_{\text{awal}}$
* **Energi Kinetik:** $EK = \frac{1}{2} m v^2$
* **Energi Kinetik Hilang:** $\Delta EK = EK_{\text{awal}} - EK_{\text{akhir}}$
