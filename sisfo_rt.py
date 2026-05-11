import os
import json
import time


# Membersihkan Layar Tampilan (Mendukung Windows dan Linux/macOS)
def bersih_layar():
    """Membersihkan tampilan konsol."""
    if os.name == "nt":
        # Untuk Windows
        os.system("cls")
    else:
        # Untuk Linux/macOS
        os.system("clear")
        
# Memuat Data Dari File JSON      
def muat_data(filename):
    """Memuat data dari file JSON. Mengembalikan list kosong jika file tidak ditemukan atau format tidak valid."""
    try:
        with open(filename, 'r') as f:
            # Memastikan file tidak kosong sebelum mencoba memuat JSON
            data = f.read()
            if not data:
                return []
            return json.loads(data)
    except FileNotFoundError:
        print(f"Error: File {filename} Tidak Ditemukan. Membuat file baru...")
        # Jika file tidak ada, buat file kosong dan kembalikan list kosong
        simpan_data([], filename)
        return []
    except json.JSONDecodeError:
        print(f"Error: Format JSON di {filename} Tidak Valid. Mengembalikan list kosong.")
        return []
    except Exception as e:
        print(f"Error tak terduga saat memuat data dari {filename}: {e}")
        return []
    
# Menyimpan Data Ke File JSON    
def simpan_data(data, filename):
    """Menyimpan data (list/dict) ke file JSON dengan indentasi 4."""
    try:
        # 'w' >> file dibuka untuk ditulis (write), akan menimpa data lama
        with open(filename, 'w') as f:
            # json.dump >> menulis objek Python ke file sebagai format JSON
            json.dump(data, f, indent=4)
        return True
    except IOError:
        print(f"Error: Gagal Menyimpan Ke File {filename}")
        return False
    
    
# --- DEKLARASI VARIABEL --- 
# ==========================

file_warga = 'data_warga.json'
file_kegiatan = 'data_kegiatan.json'
login_rt = {"rt": "rt"}
login_warga = {"warga": "warga"}


# --- PEMBUATAN SISTEM INFORMASI RT ---
# =====================================

class SistemInformasiRT:
    # Muat Data Saat Aplikasi DiJalankan
    def __init__(self):
        # Memastikan muat_data mengembalikan list agar aman dioperasikan
        self.data_warga = muat_data(file_warga)
        self.data_kegiatan = muat_data(file_kegiatan)
        self.user_role = None
        self.app_running = True
        
    
    # Tampilan Header Setiap Halaman
    def header(self, title, menu_pilih):
        # bersihkan layar
        bersih_layar() 
        print("==========================================================================================")
        print(f"                   SISTEM INFORMASI RUKUN TETANGGA - {title.upper()}               ")
        print("------------------------------------------------------------------------------------------")
        print(f"Menu Pilihan: {' | '.join(menu_pilih)}")
        print("------------------------------------------------------------------------------------------")
        print()
        # Header Info Tambahan (diperbaiki agar tidak tercetak dua kali)
        print("           SELAMAT DATANG DI SISTEM INFORMASI RUKUN TETANGGA RT 001 RW 001            ")
        print("                  KELURAHAN MEKARSARI KECAMATAN ANGGREK KOTA BEKASI                   ")
        print("               -------------------------------------------------------                ")
        print("==========================================================================================")
        print()
        
    
    # Fungsi Login
    def lakukan_login(self):
        # login sesuai username
        while self.app_running and self.user_role is None:
            bersih_layar()
            print("===============================================================")
            print("                         HALAMAN LOGIN                         ")
            print("===============================================================")
            print()
            print("  -----------------------------------------------------------  ")
            print("                  SISTEM INFORMASI RUKUN TETANGGA              ")
            print("  -----------------------------------------------------------  ")
            print()
            print("       << Akses Admin: rt/rt, Akses Warga: warga/warga >>      ")
            print("  -----------------------------------------------------------  ")
            print()
            print("---------------------")
            user = input("| Username : ")
            print("---------------------")
            pasw = input("| Password : ")
            print("---------------------")
            print()
            print("  -----------------------------------------------------------  ")
            
            if user in login_rt and pasw == login_rt[user]:
                self.user_role = 'admin'
                print("Login Admin Berhasil! Memuat Menu Utama ...")
                time.sleep(1.5)
            elif user in login_warga and pasw == login_warga[user]:
                self.user_role ='warga'
                print("Login Warga Berhasil! Memuat Menu ...")
                time.sleep(1.5)
            elif user.lower() == 'exit':
                self.app_running = False
            else:
                print("\n[-- PERINGATAN!! --] Username Atau Password Salah. Silahkan Coba Lagi Atau Ketik 'exit' Untuk Keluar.")
                time.sleep(2)
                
    # Menu Admin (RT)
    def menu_rt(self):
        while self.app_running and self.user_role == 'admin':
            # KOREKSI UTAMA: Memanggil header dengan argumen lengkap
            menu_pilihan = ["1-Data Warga", "2-Update Data", "3-Info Kegiatan", "4-Logout", "5-Exit"]
            self.header(" MENU UTAMA", menu_pilihan)
            
            pilih = input("Silahkan Pilih Menu (1-5): ")
            
            if pilih == "1":
                self.menu_data_warga()
            elif pilih == "2":
                self.menu_update_data()
            elif pilih == "3":
                self.menu_info_kegiatan()
            elif pilih == "4":
                self.user_role = None #  Kembali Ke Halaman Login
                print("Log Out Berhasil! Memuat Halaman Login ...")
                time.sleep(1)
            elif pilih == "5":
                self.app_running = False
            else:
                print("\nPilihan Tidak Valid!! Silahkan Coba Lagi.")
                time.sleep(1)
                
                
    def menu_warga(self):
        while self.app_running and self.user_role == 'warga':
            # KOREKSI: Mengganti 'Data Wraga' menjadi 'Data Warga'
            menu_pilihan = ["1-Data Warga", "2-Info Kegiatan", "3-Logout", "4-Exit"]
            self.header(" MENU UTAMA", menu_pilihan)
            
            # KOREKSI: Pilihan seharusnya hanya sampai 4 untuk warga (1, 2, 3, 4)
            pilih = input("Silahkan Pilih Menu (1-4): ") 
            
            if pilih == "1":
                self.menu_data_warga()
            elif pilih == "2":
                self.menu_info_kegiatan()
            elif pilih == "3":
                self.user_role = None #  Kembali Ke Halaman Login
                print("Log Out Berhasil! Memuat Halaman Login ...")
                time.sleep(1)
            elif pilih == "4":
                self.app_running = False
            else:
                print("\nPilihan Tidak Valid!! Silahkan Coba Lagi.")
                time.sleep(1)
        
    # SUB MENU
    def menu_data_warga(self):
        # Menampilkan Data Warga Dari JSON
        while True:
            self.header(" DATA WARGA RT 001 RW 001", ["Cetak", "Kembali"])
            
            if not self.data_warga:
                print("Data Warga RT 001 RW 001 Kosong")
            else:
                print(" ID | Nama                              | NIK              | Tgl Lahir    | No Telp      | Keaktifan     ")
                print("----|-----------------------------------|------------------|--------------|--------------|---------------")
                # KOREKSI: Menambahkan .get() untuk menghindari KeyError jika ada data JSON yang rusak/tidak lengkap
                for warga in self.data_warga:
                    print(
                        f" {warga.get('id', 'N/A'):2} | "
                        f"{warga.get('nama', 'N/A'):33} | "
                        f"{warga.get('nik', 'N/A'):15} | "
                        f"{warga.get('tgl_lahir', 'N/A'):12} | "
                        f"{warga.get('no_telp', 'N/A'):12} | "
                        f"{warga.get('keaktifan', 'N/A')}"
                    )
                print("-------------------------------------------------------------------------------------------------------------\n")
                
            pilih = input("Ketik 'Kembali' Untuk Kembali Ke Menu Sebelumnya: ").lower()
            
            if pilih == "kembali":
                break
            elif pilih == "cetak":
                print("\n[-- INFO -- ] Data Sedang DiCetak ... (Fitur ini belum diimplementasikan sepenuhnya)")
                time.sleep(1)
            else:
                print("\nPerintah Tidak Di Kenal!")
                time.sleep(1)
                
    def menu_info_kegiatan(self):
        # Menampilkan Informasi Kegiatan dari JSON
        
        while True:
            self.header("INFORMASI KEGIATAN RT 001 RW 001", ["Kembali"])
            
            if not self.data_kegiatan:
                print("Tidak Ada Informasi Kegiatan Saat Ini")
            else:
                for kegiatan in self.data_kegiatan:
                    print("----------------------------------------------")
                    print(f" Nama Kegiatan : {kegiatan.get('nama_kegiatan', 'N/A')}")
                    print(f" Tanggal       : {kegiatan.get('tanggal', 'N/A')}")
                    print(f" Waktu         : {kegiatan.get('waktu', 'N/A')}")
                    print(f" Tempat        : {kegiatan.get('tempat', 'N/A')}")
                    print(f" Keterangan    : {kegiatan.get('keterangan', 'N/A')}")
                    print("----------------------------------------------")
                    
            pilih = input("Ketik 'Kembali' Untuk Kembali Ke Menu Sebelumnya: ").lower()
            
            if pilih == "kembali":
                break
            else:
                print("\nPerintah Tidak DiKenal!!")
                time.sleep(1)
                

    def menu_update_data(self):
        # Menu Admin : Menambah, Edit dan Hapus Data Warga
        
        if self.user_role != 'admin':
            print("Akses DItolak!!. Fitur Ini Hanya Untuk Admin.")
            time.sleep(2)
            return

        while True:
            self.header("UPDATE DATA WARGA [ADMIN]", ["1-Tambah Data", "2-Edit Data", "3-Hapus Data", "4-Kembali"])
            
            pilih = input("SIlahkan Pilih Menu (1-4): ")
            
            if pilih == "1":
                self.tambah_data()
            elif pilih == "2":
                self.edit_data()
            elif pilih == "3":
                self.hapus_data()
            elif pilih == "4":
                break
            else:
                print("\nPilihan Tidak Valid !!. SIlahkan Coba Lagi.")
                time.sleep(1)
                
                
    # CRUD (Create, Read, Update, Delete)
    def tambah_data(self):
        bersih_layar()
        print("--- Tambah Data Warga Baru ---")
        
        try:
            # Mencari ID berikutnya dengan aman
            next_id = max(w.get('id', 0) for w in self.data_warga) + 1 if self.data_warga else 1
            
            print("------------------------------------------------")
            nama = input("Nama                              : ")
            nik = input("NIK                               : ")
            tgl_lahir = input("Tanggal Lahir (DD-MM-YYYY)        : ")
            alamat = input("Alamat                            : ")
            no_telp = input("No Telp                           : ")
            perkawinan = input("Status Perkawinan                 : ")
            keaktifan = input("Keaktifan (Aktif/Pasif)           : ")
            warganegara = input("Warganegara (WNI/WNA)             : ")
            print("------------------------------------------------")
            
            new_warga = {
                "id": next_id,
                "nik": nik,
                "nama": nama,
                "tgl_lahir": tgl_lahir,
                "alamat": alamat,
                "no_telp": no_telp,
                "perkawinan": perkawinan,
                "keaktifan": keaktifan,
                "warganegara": warganegara
            }
            
            self.data_warga.append(new_warga)
            if simpan_data(self.data_warga, file_warga):
                print("\n[--- SUKSES ---] Data Warga Berhasil Ditambahkan ...")
            else:
                # Rollback data jika gagal disimpan ke file
                self.data_warga.pop() 
                print("\n[--- GAGAL ---] Gagal Menyimpan Data ...")
                
        except Exception as e:
            print(f"\n[--- ERROR ---] Terjadi Kesalahan Input: {e}")
            
        input("Tekan ENTER Untuk Melanjutkan ...")
        
        
    def edit_data(self):
        bersih_layar()
        print("--- Edit Data Warga ---")
        
        self.menu_data_warga() # Tampil Data Dulu
        
        try:
            target_id = int(input("Masukkan ID Warga Yang Ingi Diedit: "))
            
            warga_to_edit = next((w for w in self.data_warga if w.get('id') == target_id), None)
            
            if warga_to_edit:
                print(f"\n Mengedit Data Untuk: {warga_to_edit.get('nama', 'N/A')}")
                
                # KOREKSI: Menggunakan .get() untuk keamanan. 
                # KOREKSI: Memperbaiki kesalahan ketik 'Keaktifan' menjadi 'keaktifan'
                warga_to_edit['nama'] = input(f"Nama ({warga_to_edit.get('nama', '')}): ") or warga_to_edit.get('nama', '')
                warga_to_edit['nik'] = input(f"Nik ({warga_to_edit.get('nik', '')}): ") or warga_to_edit.get('nik', '')
                warga_to_edit['tgl_lahir'] = input(f"Tanggal Lahir ({warga_to_edit.get('tgl_lahir', '')}): ") or warga_to_edit.get('tgl_lahir', '')
                warga_to_edit['alamat'] = input(f"Alamat ({warga_to_edit.get('alamat', '')}): ") or warga_to_edit.get('alamat', '')
                warga_to_edit['no_telp'] = input(f"No Telp. ({warga_to_edit.get('no_telp', '')}): ") or warga_to_edit.get('no_telp', '')
                warga_to_edit['perkawinan'] = input(f"Perkawinan ({warga_to_edit.get('perkawinan', '')}): ") or warga_to_edit.get('perkawinan', '')
                warga_to_edit['keaktifan'] = input(f"Keaktifan ({warga_to_edit.get('keaktifan', '')}): ") or warga_to_edit.get('keaktifan', '') # Diperbaiki
                warga_to_edit['warganegara'] = input(f"Warganegara ({warga_to_edit.get('warganegara', '')}): ") or warga_to_edit.get('warganegara', '')
                
                if simpan_data(self.data_warga, file_warga):
                    print("\n[--- SUKSES ---] Data Warga Berhasil Diperbarui !!")
                else:
                    print("\n[--- GAGAL ---] Gagal Menyimpan Perubahan Data !!")
            else:
                print(f"\n[--- PERINGATAN ---] ID Warga '{target_id}' Tidak Ditemukan !!")
                
        except ValueError:
            print("\n[--- ERROR ---] Input ID Harus Berupa Angka !!")
            
        input("Tekan ENTER Untuk Melanjutkan ...")
        
    
    def hapus_data(self):
        bersih_layar()
        print("--- Hapus Data Warga ---")
        
        self.menu_data_warga() # tampilkan data dulu
        
        try:
            target_id = int(input("Masukkan ID Warga Yang Ingin Dihapus: "))
            
            initial_count = len(self.data_warga)
            # KOREKSI: Memastikan perbandingan menggunakan .get() untuk keamanan data
            self.data_warga = [w for w in self.data_warga if w.get('id') != target_id]
            
            if len(self.data_warga) < initial_count:
                if simpan_data(self.data_warga, file_warga):
                    print(f"\n[--- SUKSES --- ] Data Warga Dengan ID {target_id} Berhasil Dihapus !!")
                else:
                    # Gagal simpan, di sini tidak ada rollback mudah, tapi pesan error sudah ada.
                    print(f"\n[--- GAGAL ---] Gagal Menyimpan Data !!")
            else:
                print(f"\n[--- PERINGATAN ---] ID Warga '{target_id}' Tidak Ditemukan !!")
                
        except ValueError:
            print("\n[--- ERROR ---] Input ID Harus Berupa Angka. !!")
            
        input("Tekan ENTER Untuk Melanjutkan ...")
        
        
    def run(self):
        # Running Aplikasi
        while self.app_running:
            if self.user_role is None:
                self.lakukan_login()
            elif self.user_role == 'admin':
                self.menu_rt()
            elif self.user_role == 'warga':
                self.menu_warga()
                
        print("\nTerima Kasih Telah Menggunakan Sistem Informasi Rukun Tetangga RT 001 RW 001. Sampai Jumpa ...")
        
        
# EKEKUSI PROGRAM #
# --------------- #

if __name__ == "__main__":
    app = SistemInformasiRT()
    app.run()