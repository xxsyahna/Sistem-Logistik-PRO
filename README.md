# 📦 Logistik Pro — Sistem Manajemen Pengiriman Paket

Aplikasi web interaktif berbasis **Streamlit** untuk mensimulasikan dan menguji alur sistem logistik pengiriman paket. Dibangun sebagai implementasi visual dari pengujian **Equivalence Class Partitioning (ECP)** dan **State Transition Testing**.

---

## 🖥️ Tampilan Aplikasi

```
┌─────────────────────────────────────────┐
│  📦 LOGISTIK PRO                        │
│  Sistem Manajemen Pengiriman Paket      │
├─────────────────────────────────────────┤
│  Status: ● DIPROSES   No. Resi: INV-.. │
├─────────────────────────────────────────┤
│  💳──────⚙️──────🚚──────✅            │
│  Belum   Diproses  Dikirim  Selesai    │
├─────────────────────────────────────────┤
│  [ Berat Paket ] [ Update Status ] [Resi]│
└─────────────────────────────────────────┘
```

---

## 🚀 Cara Menjalankan

### 1. Prasyarat

Pastikan Python **3.8+** sudah terinstall.

```bash
python --version
```

### 2. Install Dependensi

```bash
pip install streamlit
```

### 3. Jalankan Aplikasi

```bash
streamlit run app.py
```

Aplikasi akan otomatis terbuka di browser pada:
```
http://localhost:8501
```

---

## 📁 Struktur File

```
project/
├── app.py          # Aplikasi Streamlit utama
└── README.md       # Dokumentasi ini
```

---

## ✨ Fitur Utama

| Fitur | Deskripsi |
|---|---|
| **Visual Stepper** | Indikator progres 4 tahap dengan warna aktif/selesai |
| **Status Bar Real-time** | Menampilkan status pesanan terkini dengan dot berwarna |
| **Tab Berat Paket** | Form input validasi berat dengan feedback berwarna |
| **Tab Update Status** | Tombol aksi berurutan dengan guard per-state |
| **Tab Cetak Resi** | Tampilan struk resi lengkap dengan timeline riwayat |
| **Reset Pesanan** | Mulai siklus pengiriman baru dari awal |

---

## 🧪 Konsep Pengujian yang Diimplementasikan

### 1. Equivalence Class Partitioning (ECP) — Validasi Berat

Diuji melalui tab **"Berat Paket"**. Rentang valid: **1 kg – 50 kg**.

| Kelas | Rentang Input | Contoh | Hasil yang Diharapkan |
|---|---|---|---|
| Di Bawah Minimum | `< 1` | `0`, `-5`, `0.9` | ❌ Paket Ditolak |
| **Valid** | `1 – 50` | `1`, `25`, `50` | ✅ Paket Diterima |
| Di Atas Maksimum | `> 50` | `51`, `100` | ❌ Paket Ditolak |
| Non-Numerik | Teks/huruf | `"abc"`, `""` | ❌ Input Tidak Valid |

### 2. State Transition Testing — Alur Status Pengiriman

Diuji melalui tab **"Update Status"**. Alur wajib berurutan:

```
BELUM_BAYAR  →[BAYAR]→  DIPROSES  →[KIRIM]→  DIKIRIM  →[TERIMA]→  SELESAI
```

| State Awal | Aksi Valid | State Berikutnya | Aksi Invalid |
|---|---|---|---|
| `BELUM_BAYAR` | `BAYAR` | `DIPROSES` | `KIRIM`, `TERIMA` |
| `DIPROSES` | `KIRIM` | `DIKIRIM` | `BAYAR`, `TERIMA` |
| `DIKIRIM` | `TERIMA` | `SELESAI` | `BAYAR`, `KIRIM` |
| `SELESAI` | — | *(terminal)* | Semua aksi |

---

## 🔄 Panduan Penggunaan

### Skenario Happy Path (Alur Normal)

1. **Buka tab "Berat Paket"** → masukkan berat antara 1–50 kg → klik *Validasi Berat*
2. **Pindah ke tab "Update Status"** → klik **💳 Bayar**
3. Klik **🚚 Kirim** (tombol aktif setelah dibayar)
4. Klik **✅ Terima** (tombol aktif setelah dikirim)
5. **Buka tab "Cetak Resi"** → lihat struk lengkap dengan riwayat perjalanan

### Skenario Negatif (Pengujian Kesalahan)

- Masukkan berat `0` atau `51` → sistem menolak dengan pesan error merah
- Klik tombol **Kirim** sebelum **Bayar** → sistem memblokir aksi
- Masukkan berat berupa huruf (misal `"abc"`) → sistem mendeteksi input tidak valid

---

## 🎨 Desain & Teknologi

- **Framework**: [Streamlit](https://streamlit.io/)
- **Bahasa**: Python 3
- **Tema**: Dark mode dengan aksen oranye, tipografi Space Mono + Syne
- **State Management**: `st.session_state` untuk menyimpan state pesanan antar interaksi

---

## 📝 Catatan Pengembangan

- Seluruh logika bisnis (validasi, transisi state) dipisah dari kode UI untuk kemudahan pengujian
- Tidak memerlukan database — state tersimpan di session selama aplikasi berjalan
- Untuk mereset ke kondisi awal, gunakan tombol **🔄 Reset Pesanan Baru** di tab Cetak Resi
