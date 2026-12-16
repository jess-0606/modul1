def tambah(angka1, angka2):
    """Fungsi ini menjumlahkan dua angka dan mengembalikan hasilnya."""
    return angka1 + angka2

def kurang(angka1, angka2):
    """Fungsi ini mengurangkan dua angka dan mengembalikan hasilnya."""
    return angka1 - angka2

def kali(angka1, angka2):
    """Fungsi ini mengalikan dua angka dan mengembalikan hasilnya."""
    return angka1 * angka2

def bagi(angka1, angka2):
    """
    Fungsi ini membagi dua angka.
    Menambahkan penanganan jika pembagi adalah nol.
    """
    if angka2 == 0:
        return "Error: Tidak bisa dibagi dengan nol!"
    return angka1 / angka2

def pangkat(angka, pangkat):
    """Fungsi ini memangkatkan angka dengan nilai pangkat tertentu."""
    return angka ** pangkat
