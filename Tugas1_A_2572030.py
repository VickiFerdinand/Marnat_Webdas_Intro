# File : <Tugas1_A_2572030.py>
# Penulis : <Vicki Ferdinand>
# Program untuk menampilkan keluaran nilai bulan atau tahun atau minggu 
# Kamus Data
# jumlah_Hari untuk menjadi variable input
# bulan_Count untuk menghitung bulan dari jumlah hari
# minggu_Count untuk menghitung minggu dari jumlah hari
# tahun_Count untuk menghitung tahun dari jumlah

def main():
    nama_user = input("Nama: ")
    usia_user = int(input("Usia: "))
    tahun_user = int(input("tahun: "))
    result_tahun_user = tahun_user - 2026 + usia_user 
    
    print("==============================================")
    print(nama_user,"sekarang berumur", usia_user, "tahun")
    print("----------------------------------------------")
    print("Tahun",tahun_user,",", "dia berumur", result_tahun_user, "tahun")

    return 0

if __name__ == '__main__':    
    main()