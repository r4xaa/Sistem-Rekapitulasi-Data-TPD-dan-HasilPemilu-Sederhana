import time
from termcolor import colored

# ARRAY 1D
nama_tps = []

# ARRAY 2D
# [TPS, Pemilih, Suara A, Suara B]
data_tps = []

# DICTIONARY
rekap_dict = {}

# ANIMASI LOADING
def loading():

    teks = "MEMUAT SISTEM REKAP PEMILU"

    for huruf in teks:
        print(colored(huruf, "cyan"), end="", flush=True)
        time.sleep(0.05)

    print()

    for i in range(5):
        print(colored("■", "green"), end=" ", flush=True)
        time.sleep(0.3)

    print("\n")

# HEADER MENU
def header():

    print(colored("="*40, "blue"))
    print(colored("      SISTEM REKAP PEMILU", "blue"))
    print(colored("="*40, "blue"))

# ANIMASI SUKSES
def animasi_sukses():

    print()

    for i in range(3):
    
        print(colored("Menyimpan Data...", "yellow"))
        time.sleep(0.2)

    print(colored("✓ Data berhasil disimpan!", "green"))

# INPUT DATA TPS
def input_data():

    jumlah = int(input("Masukkan jumlah TPS : "))

    for i in range(jumlah):

        print(f"\nTPS ke-{i+1}")

        nama = input("Nama TPS : ")

        # ARRAY 1D
        nama_tps.append(nama)

        # VALIDASI JUMLAH PEMILIH
        while True:

            pemilih = int(input("Jumlah Pemilih : "))

            if pemilih > 0:
                break
            else:
                print(colored(
                    "Jumlah pemilih harus lebih dari 0",
                    "red"
                ))

        # VALIDASI SUARA
        while True:

            suara_a = int(input("Suara Kandidat A : "))
            suara_b = int(input("Suara Kandidat B : "))

            if suara_a + suara_b <= pemilih:
                break
            else:
                print(colored(
                    "Total suara tidak boleh melebihi jumlah pemilih!",
                    "red"
                ))

        # ARRAY 2D
        data_tps.append([
            nama,
            pemilih,
            suara_a,
            suara_b
        ])

        # DICTIONARY
        rekap_dict[nama] = {
            "pemilih": pemilih,
            "suara_a": suara_a,
            "suara_b": suara_b
        }

    animasi_sukses()

# TAMPIL ARRAY 1D
def tampil_array1d():

    print(colored("\nDAFTAR TPS", "cyan"))

    for tps in nama_tps:
        print("-", tps)

# TAMPIL ARRAY 2D
def tampil_array2d():

    print(colored("\nDATA TPS", "cyan"))

    print("-"*60)

    for data in data_tps:

        print("TPS              :", data[0])
        print("Jumlah Pemilih   :", data[1])
        print("Suara Kandidat A :", data[2])
        print("Suara Kandidat B :", data[3])

        print("-"*60)

# TAMPIL DICTIONARY
def tampil_dictionary():

    print(colored("\nDATA DICTIONARY", "cyan"))

    for key, value in rekap_dict.items():

        print(key, ":", value)

# HASIL PEMILU
def hasil_pemilu():

    total_a = 0
    total_b = 0

    for data in data_tps:

        total_a += data[2]
        total_b += data[3]

    print(colored("\nHASIL REKAP PEMILU", "magenta"))

    print("Kandidat A :", total_a)
    print("Kandidat B :", total_b)

    if total_a > total_b:

        print(colored(
            "Pemenang : Kandidat A",
            "green"
        ))

    elif total_b > total_a:

        print(colored(
            "Pemenang : Kandidat B",
            "green"
        ))

    else:

        print(colored(
            "Hasil Seri",
            "yellow"
        ))

# SIMPAN FILE
def simpan_file():

    file = open("data_pemilu.txt", "w")

    file.write("="*55 + "\n")
    file.write(
        f"{'TPS':<15}"
        f"{'Pemilih':<10}"
        f"{'Suara A':<10}"
        f"{'Suara B':<10}\n"
    )
    file.write("="*55 + "\n")

    for data in data_tps:

        file.write(
            f"{data[0]:<15}"
            f"{data[1]:<10}"
            f"{data[2]:<10}"
            f"{data[3]:<10}\n"
        )

    file.close()

    print(colored(
        "Data berhasil disimpan ke file",
        "green"
    ))

# BACA FILE
def baca_file():

    try:

        file = open("data_pemilu.txt", "r")

        print(colored("\nISI FILE", "cyan"))

        print(file.read())

        file.close()

    except:

        print(colored(
            "File belum tersedia",
            "red"
        ))

# TPS PEMILIH TERBANYAK
def tps_terbesar():

    if len(data_tps) == 0:

        print(colored(
            "Belum ada data",
            "red"
        ))
        return

    terbesar = data_tps[0]

    for data in data_tps:

        if data[1] > terbesar[1]:

            terbesar = data

    print(colored(
        "\nTPS DENGAN PEMILIH TERBANYAK",
        "magenta"
    ))

    print("TPS :", terbesar[0])

    print("Jumlah Pemilih :", terbesar[1])

# PROGRAM UTAMA
loading()

while True:

    header()

    print("1. Input Data TPS")
    print("2. Tampilkan Daftar TPS")
    print("3. Tampilkan Data TPS")
    print("4. Tampilkan Dictionary")
    print("5. Rekap Hasil Pemilu")
    print("6. TPS Pemilih Terbanyak")
    print("7. Simpan File")
    print("8. Baca File")
    print("9. Keluar")

    pilihan = input("Pilih menu : ")

    if pilihan == "1":

        input_data()

    elif pilihan == "2":

        tampil_array1d()

    elif pilihan == "3":

        tampil_array2d()

    elif pilihan == "4":

        tampil_dictionary()

    elif pilihan == "5":

        hasil_pemilu()

    elif pilihan == "6":

        tps_terbesar()

    elif pilihan == "7":

        simpan_file()

    elif pilihan == "8":

        baca_file()

    elif pilihan == "9":

        print(colored(
            "Menutup Program",
            "red"
        ), end="")

        for i in range(5):
            print(
                colored(".", "red"),
                end="",
                flush=True
            )
            time.sleep(0.4)

        print(colored(
            "\nProgram selesai",
            "green"
        ))

        break

    else:

        print(colored(
            "Pilihan tidak tersedia",
            "red"
        ))