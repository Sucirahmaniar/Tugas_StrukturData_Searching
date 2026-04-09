Nama = "SUCI RAHMANIAR"
Data = list(Nama.replace(" ", ""))
Data.sort()
def Binary_Search(Data, Cari) :
    Kiri = 0
    Kanan = len(Data) - 1
    while Kiri <= Kanan :
        Tengah = (Kiri + Kanan) // 2
        if Data[Tengah] == Cari:
            return Tengah
        elif Data[Tengah] < Cari :
            Kiri = Tengah + 1
        else :
            Kanan = Tengah - 1
    return -1

Cari = "A"
Hasil = Binary_Search(Data, Cari)
print("Data setelah diurutkan : ", Data )
if Hasil != -1 :
    print(f"Huruf '{Cari}' ditemukan pada indeks ke-{Hasil}")
else :
    print(f"Huruf '{Cari}' tidak ditemukan!")