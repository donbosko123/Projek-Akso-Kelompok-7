"""Modul tugas proyek SO. Fungsi di file ini di-import oleh process worker."""
import hashlib
import random
import urllib.request


# ================= W1: unduh satu file =================
def unduh(i, port):
    """Unduh file ke-i dari server lokal, kembalikan hash SHA-256 isinya."""
    with urllib.request.urlopen(f"http://127.0.0.1:{port}/file/{i}", timeout=60) as resp:
        data = resp.read()
    return hashlib.sha256(data).hexdigest()


# ================= W2: olah satu gambar =================
def buat_gambar(i, seed, sisi):
    """ Gambar RGB sintetis yang deterministik: list baris berisi tuple (r, g, b)."""
    rng = random.Random(seed * 100_003 + i)
    cx, cy = rng.randrange(sisi), rng.randrange(sisi)
    skala = 255 / sisi
    gambar = []
    for y in range(sisi):
        baris = []
        for x in range(sisi):
            v = max(0, 255 - int((abs(x - cx) + abs(y - cy)) * skala))
            baris.append(((v + rng.randrange(48)) % 256,
                          (v // 2 + rng.randrange(48)) % 256,
                          (255 - v + rng.randrange(48)) % 256))
        gambar.append(baris)
    return gambar


def grayscale(gambar):
    """Ubah gambar RGB menjadi grayscale (list baris berisi int 0-255) dengan rumus luminance."""
    hasil = []
    for baris in gambar:
        baris_gray = []
        for r, g, b in baris:
            nilai = int(0.299 * r + 0.587 * g + 0.114 * b)
            baris_gray.append(min(255, max(0, nilai)))
        hasil.append(baris_gray)
    return hasil


def operasi_tambahan(gray):
    """Deteksi tepi Sobel 3x3 dengan penanganan tepi clamp (replicate)."""
    tinggi = len(gray)
    lebar = len(gray[0])
    hasil = []
    for y in range(tinggi):
        y_atas = y - 1 if y > 0 else 0
        y_bawah = y + 1 if y < tinggi - 1 else tinggi - 1
        baris_atas = gray[y_atas]
        baris_tengah = gray[y]
        baris_bawah = gray[y_bawah]

        baris_hasil = []
        for x in range(lebar):
            x_kiri = x - 1 if x > 0 else 0
            x_kanan = x + 1 if x < lebar - 1 else lebar - 1

            p00 = baris_atas[x_kiri]
            p01 = baris_atas[x]
            p02 = baris_atas[x_kanan]
            p10 = baris_tengah[x_kiri]
            p12 = baris_tengah[x_kanan]
            p20 = baris_bawah[x_kiri]
            p21 = baris_bawah[x]
            p22 = baris_bawah[x_kanan]

            gx = -p00 + p02 - 2 * p10 + 2 * p12 - p20 + p22
            gy = -p00 - 2 * p01 - p02 + p20 + 2 * p21 + p22
            mag = int((gx * gx + gy * gy) ** 0.5)
            baris_hasil.append(255 if mag > 255 else mag)
        hasil.append(baris_hasil)
    return hasil


def threshold(gray, ambang):
    """Ubah setiap piksel menjadi 0 atau 255 berdasarkan ambang."""
    return [[255 if v >= ambang else 0 for v in baris] for baris in gray]


def olah_gambar(i, seed, sisi, ambang):
    """[DISEDIAKAN] Pipeline lengkap W2. Mengembalikan hash hasil agar keluaran antarvarian bisa dibandingkan."""
    g = grayscale(buat_gambar(i, seed, sisi))
    g = operasi_tambahan(g)
    biner = threshold(g, ambang)
    return hashlib.sha256(bytes(v for baris in biner for v in baris)).hexdigest()
