# File : <Tugas1_A_2572030.py>
# Penulis : <Vicki Ferdinand>
# Program untuk menampilkan keluaran nilai bulan atau tahun atau minggu 
# Kamus Data
# jumlah_Hari untuk menjadi variable input
# bulan_Count untuk menghitung bulan dari jumlah hari
# minggu_Count untuk menghitung minggu dari jumlah hari
# tahun_Count untuk menghitung tahun dari jumlah

def main():
    jumlah_Hari = int(input("Jumlah Hari ="))
    bulan_Count = jumlah_Hari//30
    minggu_Count = jumlah_Hari// 7
    tahun_Count = jumlah_Hari/365
    
    print(jumlah_Hari, "hari adalah sama dengan" ,bulan_Count, "bulan atau" ,minggu_Count, "minggu atau" ,"{0:4.3f}".format(tahun_Count), "tahun.")

    return 0

if __name__ == '__main__':    
    main()