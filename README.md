# Kalkulator Sederhana Python

## Pendahuluan

## Pendahuluan

**Kalkulator Sederhana Python** adalah program untuk menghitung angka langsung di terminal. Program ini bisa melakukan penjumlahan, pengurangan, perkalian, dan pembagian.

Program dibuat dengan bahasa Python dan tidak membutuhkan library tambahan, jadi mudah dijalankan. Proyek ini dikerjakan bersama oleh kelompok kami menggunakan Git dan GitHub.

## Fitur Utama

- ➕ **Penjumlahan** dua bilangan
- ➖ **Pengurangan** dua bilangan
- ✖️ **Perkalian** dua bilangan
- ➗ **Pembagian** dua bilangan
- 🔁 **Mode berulang**: kalkulator terus berjalan sampai pengguna memilih keluar
- 🛡️ **Validasi input**: menangani input non-angka agar program tidak crash
- 🚫 **Penanganan pembagian dengan nol**: menampilkan pesan error yang jelas
- 🔢 Mendukung **bilangan desimal** (tipe `float`)

## Panduan Instalasi

### Prasyarat

- [Python 3.8+](https://www.python.org/downloads/) sudah terpasang
- [Git](https://git-scm.com/downloads) sudah terpasang

Cek versi Python dengan perintah:

```bash
python --version
```

### Langkah Instalasi

1. **Clone repository**

   ```bash
   https://github.com/rielcarti/Kalkulator
   ```

2. **Masuk ke folder proyek**

   ```bash
   Kalkulator-main
   ```


> ℹ️ Program ini hanya memakai pustaka standar Python, jadi **tidak ada library tambahan** yang perlu diinstal.

## Panduan Menjalankan

Jalankan program dengan perintah:

```bash
main.py
```

### Contoh Penggunaan

```text
=== KALKULATOR SEDERHANA ===
Pilih operasi:
1. Penjumlahan (+)
2. Pengurangan (-)
3. Perkalian (*)
4. Pembagian (/)
5. Keluar

Masukkan pilihan (1/2/3/4/5): 1
Masukkan angka pertama: 10
Masukkan angka kedua: 5
Hasil: 10.0 + 5.0 = 15.0

Masukkan pilihan (1/2/3/4/5): 4
Masukkan angka pertama: 8
Masukkan angka kedua: 0
Hasil: 8.0 / 0.0 = Error: tidak bisa dibagi dengan nol

Masukkan pilihan (1/2/3/4/5): 5
Terima kasih telah menggunakan kalkulator!
```
