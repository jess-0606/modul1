# Contoh Implementasi Topik 1 : Sintaks, Indentasi, dan Komentar
# Program ini dibuat untuk menampilkan biodata singkat. 
# Dibuat oleh: Jesslynn Nauli
# Tanggal: 14 September 2026 

"""
Blok komentar multi-baris. 
Ini adalah contoh program Python pertama untuk praktikum. Program ini hanya akan menampilkan teks ke konsol/terminal.
""" 

# Menampilkan judul biodata 
print("\nContoh Implementasi Topik 1 : Sintaks, Indentasi, dan Komentar")
print("--- BIODATA SAYA ---") 
print("") # Memberikan baris kosong sebagai spasi 

# Menampilkan data diri 
print("Nama : Budi Santoso") 
print("NIM : 12345678") 
print("Jurusan : Teknik Geofisika") 
print("Angkatan: 2024") 

# Menampilkan hobi 
print("Hobi : Membaca buku dan bermain musik")

print("\n--- Terima Kasih ---") # \n digunakan untuk membuat baris baru

#Tugas 1 Topik 1: Modifikasi Program Biodata 
# Program Biodata Pribadi
print("\nTugas 1 Topik 1: Modifikasi Program Biodata")
print("\n--- BIODATA SAYA ---") 
print("") # Memberikan baris kosong sebagai spasi

# Menampilkan data diri 
print("Nama : Jesslynn Nauli O.P") 
print("NIM : 125120045") 
print("Jurusan : Teknik Geofisika") 
print("Angkatan: 2025") 
# Menampilkan hobi 
print("Hobi : Mendengar musik") 
print("\n--- Terima Kasih ---") # \n digunakan untuk membuat baris baru

#Tugas 2 Topik 1: Perbaiki Kode Rusak
print("\nTugas 2 Topik 1: Perbaiki Kode Rusak")
# Kode yang rusak 
# if 5 > 2: 
# print("Lima lebih besar dari dua!")

# Kode yang benar
if 5 > 2: 
    print("\nLima lebih besar dari dua!") #menambahkan indentasi dengan 4 baris karena print tidak masuk ke dalam statement if

# Contoh Implementasi Topik 2 : Variabel dan Tipe Data
print("\nContoh Implementasi Topik 2 : Variabel dan Tipe Data")
print("--- Kalkulator Luas & Keliling Persegi Panjang ---") 

# Deklarasi variabel untuk panjang dan lebar 
# Kita menggunakan float() untuk mengubah input teks menjadi angka desimal 
panjang = float(input("Masukkan panjang (cm): ")) 
lebar = float(input("Masukkan lebar (cm): ")) 

# Proses perhitungan 
# Simpan hasil perhitungan ke dalam variabel baru 
luas = panjang * lebar 
keliling = 2 * (panjang + lebar) 

# Menampilkan hasil 
print("\n--- Hasil Perhitungan ---") 

# f"" adalah f-string, cara mudah untuk menggabungkan variabel dan teks 
print(f"Panjang: {panjang} cm") 
print(f"Lebar : {lebar} cm") 
print("-------------------------") 
print(f"Luas : {luas} cm^2") 
print(f"Keliling : {keliling} cm")

#Tugas 1 Topik 2: Kalkulator Luas Lingkaran 
print("\nTugas 1 Topik 2: Kalkulator Luas Lingkaran ")
print("--- Kalkulator Luas  ---") 

# Deklarasi variabel untuk panjang dan lebar 
# Kita menggunakan float() untuk mengubah input teks menjadi angka desimal 
pi = 3.14
jari_jari = float(input("Masukkan jari-jari lingkaran(cm): ")) #jari-jari lingkaran 

# Proses perhitungan 
# Simpan hasil perhitungan ke dalam variabel baru 

luas = pi * (jari_jari ** 2)

# Menampilkan hasil 
print("Luas lingkaran adalah:", luas)

# f"" adalah f-string, cara mudah untuk menggabungkan variabel dan teks 
print(f"Jari-jari: {jari_jari} cm") 
print("-------------------------") 
print(f"Luas : {luas} cm^2") 

#Tugas 2 Topik 2: Variabel Data Diri 
print("\nTugas 2 Topik 2: Variabel Data Diri")
print("--- Variabel Data Diri  ---") 
nama = "Jesslynn N.O.P"                  # String
umur = 19                      # Integer
tinggi_badan = 1.56            # Float (dalam meter)
status_mahasiswa = "Aktif"      # Boolean

# Mengubah boolean menjadi teks "aktif" atau "tidak aktif"
status_teks = "aktif" if status_mahasiswa else "tidak aktif"

# Mencetak semua variabel dalam satu kalimat informatif menggunakan f-string
print(f"Halo, nama saya {nama}, umur saya {umur} tahun, tinggi badan saya {tinggi_badan} meter, dan status mahasiswa saya adalah {status_mahasiswa}.")

# Contoh Implementasi Topik 3 : Operator Python
print("\nContoh Implementasi Topik 3 : Operator Python")

# Inisialisasi variabel harga dan jumlah 
harga_buku_a = 50000 # int 
harga_buku_b = 75000 # int
jumlah_buku_a = int(input("Jumlah buku A yang dibeli: ")) 
jumlah_buku_b = int(input("Jumlah buku B yang dibeli: ")) 

# Operator Aritmatika: Menghitung subtotal 
subtotal = (harga_buku_a * jumlah_buku_a) + (harga_buku_b * jumlah_buku_b) 

# Operator Aritmatika: Menghitung PPN 11% 
ppn = subtotal * 0.11 # 11/100 

# Operator Penugasan (+=): Menghitung total akhir 
total_bayar = subtotal 
total_bayar += ppn 

# Menampilkan rincian belanja 
print("\n--- Struk Belanja ---") 
print(f"Subtotal : Rp {subtotal}") 
print(f"PPN (11%) : Rp {ppn}") 
print(f"Total Bayar : Rp {total_bayar}") 
print("-----------------------") 

# Operator Perbandingan dan Logika 
# Cek apakah pelanggan berhak mendapat bonus pulpen (belanja > 200rb) 
dapat_bonus = total_bayar > 200000 

print(f"Apakah berhak dapat bonus? {dapat_bonus}") 

# Contoh lain: Cek apakah pelanggan membeli kedua jenis buku 
beli_keduanya = jumlah_buku_a > 0 and jumlah_buku_b > 0 
print(f"Membeli kedua jenis buku? {beli_keduanya}")

#Tugas 1 Topik 3: Konverter Suhu
print("\nTugas 1 Topik 3: Konverter Suhu")
# mengkonversi suhu dari Celcius ke Fahrenheit.
# Rumus: F = (C * 9/5) + 32

print(" Konverter Suhu Celcius ke Fahrenheit ")

# Meminta input suhu dari pengguna
# float() dipakai agar input teks diubah jadi angka desimal
celcius = float(input("Masukkan suhu dalam Celcius (°C): "))

# Proses perhitungan menggunakan operator aritmatika
fahrenheit = (celcius * 9/5) + 32

# Menampilkan hasil
print("\n--- Hasil Konversi ---")
print(f"Suhu Celcius    : {celcius} °C")
print(f"Suhu Fahrenheit : {fahrenheit} °F")
print("----------------------")

#Tugas 2 Topik 3: Cek Angka Ganjil/Genap
print("\nTugas 2 Topik 3: Cek Angka Ganjil/Genap")
print("--- Cek Bilangan Ganjil atau Genap ---")

# Meminta input bilangan bulat dari pengguna
angka = int(input("Masukkan sebuah bilangan bulat: "))

# Operator modulus (%) untuk mencari sisa bagi
# Jika sisa bagi 2 sama dengan 0, berarti bilangan genap
sisa_bagi = angka % 2
is_genap = sisa_bagi == 0  # Operator perbandingan, hasilnya True/False

# Menampilkan hasil
print("\n--- Hasil ---")
if is_genap:
    print(f"Bilangan {angka} adalah bilangan GENAP")
else:
    print(f"Bilangan {angka} adalah bilangan GANJIL")

# Contoh Implementasi Topik 4 : Struktur Data
# List: Menyimpan nama-nama buah yang tersedia
daftar_buah = ["Apel", "Jeruk", "Mangga", "Anggur"]
print(f"Buah tersedia: {daftar_buah}")

# Menambah buah baru ke dalam list
daftar_buah.append("Pisang")
print(f"Update buah tersedia: {daftar_buah}")

# Menghapus buah dari list
daftar_buah.remove("Mangga")
print(f"Update setelah mangga habis: {daftar_buah}")

print("-" * 20)

# Dictionary: Menyimpan detail harga dan stok per buah
# Kunci: nama buah, Nilai: dictionary lain berisi harga dan stok
inventaris = {
    "Apel": {"harga_per_kg": 25000, "stok_kg": 10},
    "Jeruk": {"harga_per_kg": 15000, "stok_kg": 25},
    "Anggur": {"harga_per_kg": 40000, "stok_kg": 8}
}

# Mengakses data spesifik
harga_apel = inventaris["Apel"]["harga_per_kg"]
print(f"Harga Apel per kg: Rp {harga_apel}")

# Mengupdate stok
inventaris["Jeruk"]["stok_kg"] -= 5 # Jeruk terjual 5 kg
stok_jeruk_terbaru = inventaris["Jeruk"]["stok_kg"]
print(f"Stok Jeruk terbaru: {stok_jeruk_terbaru} kg")

print("-" * 20)

# Tuple: Menyimpan data yang tidak akan berubah, misal kode supplier
kode_supplier = ("SUP001", "SUP007", "SUP015")
print(f"Kode Supplier Buah: {kode_supplier}")

# Set: Mencari tahu jenis kemasan unik yang digunakan
kemasan = ["Kardus", "Plastik", "Kardus", "Keranjang", "Plastik"]
jenis_kemasan_unik = set(kemasan)
print(f"Jenis kemasan yang digunakan (unik): {jenis_kemasan_unik}")

#Tugas 1 Topik 4: Daftar Belanja
# Membuat list kosong bernama daftar_belanja
daftar_belanja = []

# Meminta pengguna memasukkan 3 barang dan menambahkannya ke list
barang1 = input("Masukkan barang belanjaan pertama: ")
daftar_belanja.append(barang1)

barang2 = input("Masukkan barang belanjaan kedua: ")
daftar_belanja.append(barang2)

barang3 = input("Masukkan barang belanjaan ketiga: ")
daftar_belanja.append(barang3)

# Mencetak daftar belanja final
print("\nDaftar Belanja Final:")
print(daftar_belanja)

#Tugas 2 Topik 4: Kontak Telepon
# Membuat dictionary kontak teman
kontak_teman = {
    "nama": "Andi Pratama",
    "no_hp": "081234567890",
    "email": "andi.pratama@email.com"
}

# Mencetak nomor HP dengan mengakses kunci "no_hp"
print(f"Nomor HP {kontak_teman['nama']}: {kontak_teman['no_hp']}")

# Contoh Implementasi Topik 5 : Kontrol Alur Program
# --- Skenario 1: Menilai satu mahasiswa ---
print("--- Program Penilaian Grade Tunggal ---")
nilai_mhs = int(input("Masukkan nilai mahasiswa (0-100): "))

grade = ""
# Struktur Percabangan if-elif-else
if nilai_mhs >= 85:
    grade = "A"
elif nilai_mhs >= 75:
    grade = "B"
elif nilai_mhs >= 60:
    grade = "C"
elif nilai_mhs >= 50:
    grade = "D"
else:
    grade = "E"

print(f"Nilai: {nilai_mhs}, Grade: {grade}")
print("\n" + "="*30 + "\n")

# --- Skenario 2: Memproses daftar nilai dan validasi ---
print("--- Program Penilaian Batch ---")
daftar_nilai = [88, 72, 95, -10, 65, 55]
print(f"Data nilai yang akan diproses: {daftar_nilai}")

# Perulangan for untuk memproses setiap nilai dalam list
for nilai in daftar_nilai:
    # Validasi: Jika nilai di luar rentang 0-100
    if nilai < 0 or nilai > 100:
        print(f"Ditemukan nilai tidak valid ({nilai}). Proses iterasi ini diabaikan.")
        continue # Lanjut ke nilai berikutnya
        # Jika ingin berhenti total, ganti 'continue' dengan 'break'

    # Logika grade yang sama seperti di atas
    if nilai >= 85:
        grade = "A"
    elif nilai >= 75:
        grade = "B"
    elif nilai >= 60:
        grade = "C"
    elif nilai >= 50:
        grade = "D"
    else:
        grade = "E"

    print(f"Nilai {nilai} mendapatkan Grade {grade}")

# --- Skenario 3: Loop dengan while untuk input ---
print("\n--- Program Input Nilai Berulang ---")
while True:
    input_user = input("Masukkan nilai (atau ketik 'selesai' untuk keluar): ")
    if input_user.lower() == 'selesai':
        break # Keluar dari while loop
    
    nilai = int(input_user)
    # Logika grade yang sama...
    # (disederhanakan untuk contoh)
    if nilai >= 60:
        print("Status: LULUS")
    else:
        print("Status: TIDAK LULUS")

#Tugas 1 Topik 5: Tebak Angka
print("\nTugas 1 Topik 5: Tebak Angka")
print("--- Permainan Tebak Angka ---")
print("Tebak angka rahasia antara 1 sampai 100!")

# Angka rahasia
angka_rahasia = 17
jumlah_tebakan = 0

# Perulangan while terus berjalan sampai tebakan benar
while True:
    tebakan = int(input("\nMasukkan tebakan Anda: "))
    jumlah_tebakan += 1

    if tebakan < angka_rahasia:
        print("Terlalu kecil! Coba lagi.")
    elif tebakan > angka_rahasia:
        print("Terlalu besar! Coba lagi.")
    else:
        print(f"Selamat! Tebakan Anda benar, angkanya adalah {angka_rahasia}.")
        print(f"Anda menebak sebanyak {jumlah_tebakan} kali.")
        break  # Keluar dari while loop

 #Tugas 2 Topik 5: Cetak Bilangan Genap
print("\nTugas 2 Topik 5: Cetak Bilangan Genap")
print("--- Bilangan Genap dari 1 sampai 20 ---")

# range(1, 21) menghasilkan angka 1 sampai 20 (batas atas tidak ikut)
for angka in range(1, 21):
    # Cek apakah angka habis dibagi 2
    if angka % 2 == 0:
        print(angka)

#Tugas 1 Topik 6: Fungsi Greeting
print("\nTugas 1 Topik 6: Fungsi Greeting")
def buat_salam(nama):
    """Fungsi ini mengembalikan string sapaan untuk nama yang diberikan."""
    return f"Selamat pagi, {nama}!"

# Memanggil fungsi dengan nama Anda (ganti "Budi" dengan nama Anda)
hasil = buat_salam("Budi")
print(hasil)

#Tugas 2 Topik 6: Perluas Library Kalkulator
print("\nTugas 2 Topik 6: Perluas Library Kalkulator")
def buat_salam(nama):
    """Fungsi ini mengembalikan string sapaan untuk nama yang diberikan."""
    return f"Selamat pagi, {nama}!"

# Memanggil fungsi dengan nama Anda (ganti "Budi" dengan nama Anda)
hasil = buat_salam("Budi")
print(hasil)
