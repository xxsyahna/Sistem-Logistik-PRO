import datetime
                    
class SistemLogistik:
    def __init__(self, id_resi: str):
        # Inisialisasi awal sistem
        self.id_resi = id_resi
        self.state = "BELUM_BAYAR"
        self.berat_paket = 0.0
        self.riwayat_status = [f"[{self._get_waktu()}] Pesanan dibuat. Status: BELUM_BAYAR"]

    def _get_waktu(self) -> str:
        """Fungsi internal untuk mengambil waktu saat ini."""
        return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def cek_berat_paket(self, berat) -> str:
        """
        Validasi berat paket (Target Pengujian ECP).
        Rentang valid: 1 kg - 50 kg.
        """
        # Proteksi: Mencegah program error (crash) jika user menginput teks huruf
        try:
            berat_float = float(berat)
        except ValueError:
            return " Input Tidak Valid: Berat harus berupa angka."
        
        # Logika Pengujian ECP
        if berat_float < 1:
            return " Paket Ditolak: Berat di bawah batas minimum (1 kg)."
        elif 1 <= berat_float <= 50:
            self.berat_paket = berat_float
            return f" Paket Diterima: Berat {self.berat_paket} kg masuk dalam rentang pengiriman."
        else:
            return " Paket Ditolak: Berat melebihi batas maksimum (50 kg)."

    def update_status(self, aksi: str) -> str:
        """
        Update status pengiriman (Target Pengujian State Transition).
        Alur: BELUM_BAYAR -> DIPROSES -> DIKIRIM -> SELESAI
        """
        aksi = aksi.upper()
        
        if self.state == "BELUM_BAYAR":
            if aksi == "BAYAR":
                self.state = "DIPROSES"
                self.riwayat_status.append(f"[{self._get_waktu()}] Pembayaran berhasil diverifikasi.")
                return " Pembayaran Berhasil! Status saat ini: DIPROSES"
            return " Gagal: Lakukan pembayaran (Aksi: BAYAR) terlebih dahulu."
                
        elif self.state == "DIPROSES":
            if aksi == "KIRIM":
                self.state = "DIKIRIM"
                self.riwayat_status.append(f"[{self._get_waktu()}] Paket diserahkan ke kurir.")
                return " Barang Berangkat! Status saat ini: DIKIRIM"
            return " Gagal: Paket sedang disiapkan, aksi harus berurutan."
                
        elif self.state == "DIKIRIM":
            if aksi == "TERIMA":
                self.state = "SELESAI"
                self.riwayat_status.append(f"[{self._get_waktu()}] Paket telah diterima pelanggan.")
                return " Barang Sampai! Status saat ini: SELESAI"
            return " Gagal: Paket masih dalam perjalanan (Belum bisa diterima)."
                
        elif self.state == "SELESAI":
            return "ℹ Transaksi sudah ditutup. Tidak ada aksi lebih lanjut."

    def cetak_resi(self):
        """Mencetak struk logistik dan riwayat perjalanan barang."""
        print("\n" + "="*45)
        print(" 📄 RESI PENGIRIMAN - LOGISTIK PRO 📄")
        print("="*45)
        print(f"No. Resi     : {self.id_resi}")
        print(f"Berat Paket  : {self.berat_paket} kg")
        print(f"Status Akhir : {self.state}")
        print("-" * 45)
        print("Riwayat Perjalanan:")
        for riwayat in self.riwayat_status:
            print(f" > {riwayat}")
        print("="*45 + "\n")


# ==========================================
# ANTARMUKA TERMINAL INTERAKTIF (CLI)
# ==========================================
def main():
    print(" SELAMAT DATANG DI SISTEM LOGISTIK ")
    # Membuat objek aplikasi dengan nomor resi dummy
    app = SistemLogistik("INV-213-2026") 
    
    while True:
        print(f"\n[ Status Pesanan Saat Ini: {app.state} ]")
        print("Menu Utama:")
        print("1. Masukkan Berat Paket (Uji ECP)")
        print("2. Bayar Pesanan      (Aksi -> BAYAR)")
        print("3. Kirim Pesanan      (Aksi -> KIRIM)")
        print("4. Konfirmasi Terima  (Aksi -> TERIMA)")
        print("5. Cetak Resi & Riwayat")
        print("0. Keluar Aplikasi")
        
        pilihan = input("Pilih menu (0-5): ")
        print("-" * 40)
        
        if pilihan == "1":
            berat = input("Masukkan berat paket (kg): ")
            print(app.cek_berat_paket(berat))
        elif pilihan == "2":
            print(app.update_status("BAYAR"))
        elif pilihan == "3":
            print(app.update_status("KIRIM"))
        elif pilihan == "4":
            print(app.update_status("TERIMA"))
        elif pilihan == "5":
            app.cetak_resi()
        elif pilihan == "0":
            print("Terima kasih telah menggunakan layanan kami!")
            break
        else:
            print(" Pilihan tidak valid, masukkan angka 0-5.")

if __name__ == "__main__":
    main()
