daftar_tugas = []

def tambah_tugas():
    print("Silahkan tambahkan tugas baru\n")
    tugas_baru = input("Masukkan tugas: ")
    daftar_tugas.append(tugas_baru)
    print(f"Tugas {tugas_baru} telah ditambahkan")

def lihat_tugas():
    print("--- Daftar Tugas ---")
    if len(daftar_tugas) == 0:
        print("Belum ada tugas yang ditambahkan")
    else:
        for nomor, tugas in enumerate(daftar_tugas, start=1):
            print(f"{nomor}. {tugas}")

def ubah_tugas():
    print("--- Ubah Tugas ---")
    lihat_tugas()

    nama_tugas = input("Masukkan nama tugas yang ingin diubah: ")
    if nama_tugas in daftar_tugas:
        nama_baru = input("Masukkan nama tugas baru: ")
        index = daftar_tugas.index(nama_tugas)
        daftar_tugas[index] = nama_baru
        print(f"Tugas {nama_tugas} telah diubah menjadi {nama_baru}")
    else:
        print(f"Tugas {nama_tugas} tidak ditemukan")

def hapus_tugas():
    print("--- Hapus Tugas ---")
    lihat_tugas()

    nama_tugas = input("Masukkan nama tugas yang ingin dihapus: ")
    if nama_tugas in daftar_tugas:
        daftar_tugas.remove(nama_tugas)
        print(f"Tugas {nama_tugas} telah dihapus")
    else:
        print(f"Tugas {nama_tugas} tidak ditemukan")

def main():
    while True:
        print("\n---- Daftar Tugas ----")
        print("1. Tambah Tugas")
        print("2. Lihat Tugas")
        print("3. Ubah Tugas")
        print("4. Hapus Tugas")
        print("5. Keluar")

        pilihan = input("Pilih (1-4): ")
        print("-----------------------")

        if pilihan == '1':
            tambah_tugas()
        elif pilihan == '2':
            lihat_tugas()
        elif pilihan == '3':
            ubah_tugas()
        elif pilihan == '4':
            hapus_tugas()
        elif pilihan == '5':
            print("Anda keluar dari program")
            break

if __name__ == "__main__":
    main()