def tambah(a, b):
    return a + b

def kurang(a, b):
    return a - b

def kali(a, b):
    return a * b

"""Operasi lanjutan kalkulator (Anggota 3)."""


def bagi(a, b):
    """Mengembalikan hasil a / b. Error jika b = 0."""
    if b == 0:
        raise ZeroDivisionError("Pembagi tidak boleh nol")
    return a / b


def pangkat(a, b):
    """Mengembalikan a pangkat b."""
    return a ** b


def modulus(a, b):
    """Mengembalikan sisa bagi a % b. Error jika b = 0."""
    if b == 0:
        raise ZeroDivisionError("Pembagi tidak boleh nol")
    return a % b

from operasi_dasar import tambah, kurang, kali
from operasi_lanjutan import bagi, pangkat, modulus

MENU = """
===== KALKULATOR =====
1. Tambah      (+)
2. Kurang      (-)
3. Kali        (x)
4. Bagi        (/)
5. Pangkat     (^)
6. Modulus     (%)
7. Lihat riwayat
0. Keluar
======================"""

OPERASI = {
    "1": ("+", tambah),
    "2": ("-", kurang),
    "3": ("x", kali),
    "4": ("/", bagi),
    "5": ("^", pangkat),
    "6": ("%", modulus),
}


def input_angka(pesan):
    """Meminta angka dari pengguna sampai input valid."""
    while True:
        try:
            return float(input(pesan))
        except ValueError:
            print("Input tidak valid, masukkan angka!")


def main():
    riwayat = []
    while True:
        print(MENU)
        pilihan = input("Pilih menu: ").strip()

        if pilihan == "0":
            print("Terima kasih, sampai jumpa!")
            break
        elif pilihan == "7":
            if not riwayat:
                print("Belum ada riwayat perhitungan.")
            else:
                print("\n--- Riwayat ---")
                for i, item in enumerate(riwayat, 1):
                    print(f"{i}. {item}")
        elif pilihan in OPERASI:
            simbol, fungsi = OPERASI[pilihan]
            a = input_angka("Masukkan angka pertama : ")
            b = input_angka("Masukkan angka kedua   : ")
            try:
                hasil = fungsi(a, b)
                teks = f"{a:g} {simbol} {b:g} = {hasil:g}"
                print("Hasil:", teks)
                riwayat.append(teks)
            except ZeroDivisionError:
                print("Error: tidak bisa membagi dengan nol!")
        else:
            print("Pilihan tidak tersedia, coba lagi.")


if __name__ == "__main__":
    main()
