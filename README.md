Proyek Akhir Arsitektur Komputer & Sistem Operasi (AKSO) - Kelompok 7

Analisis Perbandingan Kinerja Threading, Multiprocessing, dan Asyncio pada Beban Kerja I/O-Bound dan CPU-Bound

Repository ini berisi kode program, data pengujian, grafik analisis, serta laporan evaluasi proyek akhir mata kuliah Arsitektur Komputer & Sistem Operasi (Kelas 2026C, Prodi S1 Sains Data, FMIPA UNESA).

Anggota Kelompok 7
Nira Oktavia Agusna** (26031554014)
Don Bosko Kevin Sitanggang** (26031554019)
Anisa Dwi Pratiwi** (26031554157)

Daftar Berkas Utama:
LAPORAN_PROYEK_AKHIR_AKSO_15hlm.pdf : Laporan evaluasi lengkap proyek akhir (15 halaman).
Proyek_Arsitektur_Komputer_SO.ipynb : Notebook utama eksperimen, pengujian varian (V1–V4b), dan visualisasi hasil.
tugas.py : Modul definisi beban kerja W1 (I/O-bound) dan W2 (CPU-bound Sobel 3×3).
server_lokal.py` & `pemantau_lokal.py : Server HTTP lokal dan pemantau CPU per core serta memori (RSS) secara terisolasi.
hasil_mentah.csv, hipotesis.json, konfig_kelompok.json : Dataset hasil pengukuran, konfigurasi eksperimen, dan hipotesis awal.
grafik1_speedup.png, grafik2_cpu_per_core.png, grafik3_context_switch.png : Grafik visualisasi hasil analisis performa.
