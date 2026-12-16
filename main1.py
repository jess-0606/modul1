# Ini adalah file utama program kita.
# Kita akan mengimpor library yang sudah kita buat.
import kalkulator_lib

def tampilkan_menu():
    """Fungsi untuk menampilkan menu pilihan kepada pengguna."""
    print("\n--- Kalkulator Sederhana ---")
    print("1. Penjumlahan")
    print("2. Pengurangan")
    print("3. Perkalian")
    print("4. Pembagian")
    print("5. Keluar")

# Program utama berjalan dalam loop while
while True:
    tampilkan_menu()
    pilihan = input("Pilih operasi (1/2/3/4/5): ")

    if pilihan == '5':
        print("Terima kasih telah menggunakan kalkulator!")
        break

    if pilihan in ['1', '2', '3', '4']:
        try:
            a = float(input("Masukkan angka pertama: "))
            b = float(input("Masukkan angka kedua: "))
        except ValueError:
            print("Input tidak valid. Harap masukkan angka.")
            continue

        hasil = None
        if pilihan == '1':
            # Memanggil fungsi 'tambah' dari modul kalkulator_lib
            hasil = kalkulator_lib.tambah(a, b)
        elif pilihan == '2':
            hasil = kalkulator_lib.kurang(a, b)
        elif pilihan == '3':
            hasil = kalkulator_lib.kali(a, b)
        elif pilihan == '4':
            hasil = kalkulator_lib.bagi(a, b)
        
        print(f"Hasilnya adalah: {hasil}")

    else:
        print("Pilihan tidak valid. Silakan coba lagi.")