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
## Dokumentasi Teknis

### Flowchart Program

Keterangan simbol: `[ ]` = proses / input / output, `< >` = percabangan (keputusan), `( )` = awal / akhir program.

```text
(MULAI)
   |
   v
[Tampilkan menu operasi] <-----------------------------+
   |                                                   |
   v                                                   |
[Input pilihan]                                        |
   |                                                   |
   v                                                   |
<Pilihan = 5?> --Ya--> [Pesan terima kasih] --> (SELESAI)
   |                                                   |
 Tidak                                                 |
   |                                                   |
   v                                                   |
<Pilihan 1 - 4?> --Tidak--> [Pilihan tidak valid] -----+
   |                                                   |
  Ya                                                   |
   |                                                   |
   v                                                   |
[Input angka pertama & kedua]                          |
   |                                                   |
   v                                                   |
<Input berupa angka?> --Tidak--> [Input tidak valid] --+
   |                                                   |
  Ya                                                   |
   |                                                   |
   v                                                   |
<Operasi yang dipilih?>                                |
   |                                                   |
   |-- 1 --> [tambah: a + b] ---+                      |
   |-- 2 --> [kurang: a - b] ---+                      |
   |-- 3 --> [kali: a * b] -----+                      |
   |-- 4 --> <b = 0?>           |                      |
               |                |                      |
               |-- Tidak --> [bagi: a / b] --+         |
               |                |             |        |
               |                v             v        |
               |           [Tampilkan hasil] -------->-+
               |                                       |
               +-- Ya --> [Error: dibagi nol] -------->+
```

### Penjelasan Alur

1. Program dimulai dan menampilkan menu operasi.
2. Pengguna memasukkan pilihan menu (1-5).
3. Jika memilih **5**, program menampilkan pesan penutup lalu berhenti.
4. Jika pilihan di luar 1-4, program menampilkan pesan tidak valid dan kembali ke input pilihan.
5. Jika pilihan valid, pengguna memasukkan dua angka. Bila input bukan angka (`ValueError`), program memberi peringatan dan kembali ke menu.
6. Program memanggil fungsi sesuai operasi yang dipilih, lalu menampilkan hasilnya.
7. Pada operasi pembagian, program memeriksa apakah pembagi sama dengan nol sebelum menghitung.
8. Proses diulang sampai pengguna memilih keluar.

### Daftar Fungsi

| Fungsi | Parameter | Keterangan |
|--------|-----------|------------|
| `tambah(a, b)` | `a`, `b` (float) | Mengembalikan hasil `a + b` |
| `kurang(a, b)` | `a`, `b` (float) | Mengembalikan hasil `a - b` |
| `kali(a, b)` | `a`, `b` (float) | Mengembalikan hasil `a * b` |
| `bagi(a, b)` | `a`, `b` (float) | Mengembalikan `a / b`, atau pesan error jika `b == 0` |
| `kalkulator()` | - | Fungsi utama: menampilkan menu, menerima input, dan mengatur loop program |

## Daftar Kontributor

| No | Nama | NIM | Akun GitHub | Peran / Kontribusi |
|----|------|-----|-------------|--------------------|
| 1 | Azriel Ignacio Tandawuya | 260211060069 | [rielcarti](https://github.com/rielcarti) | Project Maintainer, Panduan Instalasi & Flowchart |
| 2 | I Ray Richard Martin Supriadi | 260211060074 | [RayR](https://github.com/isupriadi026-collab) | Judul, Pendahuluan & Fitur Utama |
| 3 | Abel Louis Yonatan Purba | 260211060067 | [Louis121715](https://github.com/Louis121715) | Panduan Menjalankan & Daftar Kontributor |
