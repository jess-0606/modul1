import kalkulator_lib
def tampilkan_menu():
    """Fungsi untuk menampilkan menu pilihan kepada pengguna."""
    print("\n--- Kalkulator Sederhana ---")
    print("1. Penjumlahan")
    print("2. Pengurangan")
    print("3. Perkalian")
    print("4. Pembagian")
    print("5. Pangkat")
    print("6. Keluar")

# Program utama berjalan dalam loop while
while True:
    tampilkan_menu()
    pilihan = input("Pilih operasi (1/2/3/4/5/6): ")

    if pilihan == '6':
        print("Terima kasih telah menggunakan kalkulator!")
        break

    if pilihan in ['1', '2', '3', '4', '5']:
        try:
            if pilihan == '5':
                a = float(input("Masukkan angka (basis): "))
                b = float(input("Masukkan pangkat: "))
            else:
                a = float(input("Masukkan angka pertama: "))
                b = float(input("Masukkan angka kedua: "))
        except ValueError:
            print("Input tidak valid. Harap masukkan angka.")
            continue

        hasil = None

        if pilihan == '1':
            hasil = kalkulator_lib.tambah(a, b)
        elif pilihan == '2':
            hasil = kalkulator_lib.kurang(a, b)
        elif pilihan == '3':
            hasil = kalkulator_lib.kali(a, b)
        elif pilihan == '4':
            hasil = kalkulator_lib.bagi(a, b)
        elif pilihan == '5':
            hasil = kalkulator_lib.pangkat(a, b)

        print(f"Hasilnya adalah: {hasil}")
    else:
        print("Pilihan tidak valid. Silakan coba lagi.")