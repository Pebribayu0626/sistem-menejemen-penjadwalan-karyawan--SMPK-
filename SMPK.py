import datetime



class Karyawan:
    def __init__(self, id_karyawan, nama):
        self.id_karyawan = id_karyawan
        self.nama = nama




class JadwalShift:
    def __init__(self):
        self.data_jadwal = {}

    def tambah_shift(self, karyawan, tanggal, tipe_shift):
        """
        tipe_shift: 'Pagi', 'Siang', 'Malam'
        tanggal: format 'YYYY-MM-DD'
        """
        if tanggal not in self.data_jadwal:
            self.data_jadwal[tanggal] = []
        

        entry = {
            "id": karyawan.id_karyawan,
            "nama": karyawan.nama,
            "shift": tipe_shift
        }
        self.data_jadwal[tanggal].append(entry)
        print(f"✅ Jadwal berhasil ditambahkan: {karyawan.nama} -> {tipe_shift} ({tanggal})")



    def lihat_jadwal(self, tanggal):
        print(f"\n--- Jadwal Karyawan Tanggal: {tanggal} ---")
        if tanggal in self.data_jadwal:
            for shift in self.data_jadwal[tanggal]:
                print(f"[{shift['shift']}] {shift['nama']} (ID: {shift['id']})")
        else:
            print("Tidak ada jadwal untuk tanggal ini.")


# --- Contoh Penggunaan ---


# 1. Inisialisasi Sistem
sistem_shift = JadwalShift()





# 2. Buat Data Karyawan
karyawan1 = Karyawan("EMP001", "Andi")
karyawan2 = Karyawan("EMP002", "Budi")
karyawan3 = Karyawan("EMP003", "Siti")



# 3. Input Jadwal
sistem_shift.tambah_shift(karyawan1, "2026-10-27", "Pagi")
sistem_shift.tambah_shift(karyawan2, "2026-10-27", "Siang")
sistem_shift.tambah_shift(karyawan3, "2026-10-27", "Malam")





# 4. Tampilkan Jadwal
sistem_shift.lihat_jadwal("2026-10-27")
