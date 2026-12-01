def tambah(a, b):
    return a + b

def kurang(a, b):
    return a - b

def kali(a, b):
    return a * b

def bagi(a, b):
    if b == 0:
        return "Error: tidak bisa dibagi dengan nol"
    return a / b

def kalkulator():
    print("=== KALKULATOR SEDERHANA ===")
    print("Pilih operasi:")
    print("1. Penjumlahan (+)")
    print("2. Pengurangan (-)")
    print("3. Perkalian (*)")
    print("4. Pembagian (/)")
    print("5. Keluar")

    while True:
        pilihan = input("\nMasukkan pilihan (1/2/3/4/5): ")

        if pilihan == "5":
            print("Terima kasih telah menggunakan kalkulator!")
            break

        if pilihan in ("1", "2", "3", "4"):
            try:
                angka1 = float(input("Masukkan angka pertama: "))
                angka2 = float(input("Masukkan angka kedua: "))
            except ValueError:
                print("Input tidak valid, masukkan angka saja.")
                continue

            if pilihan == "1":
                print(f"Hasil: {angka1} + {angka2} = {tambah(angka1, angka2)}")
            elif pilihan == "2":
                print(f"Hasil: {angka1} - {angka2} = {kurang(angka1, angka2)}")
            elif pilihan == "3":
                print(f"Hasil: {angka1} * {angka2} = {kali(angka1, angka2)}")
            elif pilihan == "4":
                print(f"Hasil: {angka1} / {angka2} = {bagi(angka1, angka2)}")
        else:
            print("Pilihan tidak valid, coba lagi.")

kalkulator()