# RapScrcpy (`R4xDesk`)

Desktop GUI ringan untuk **Android Screen Mirroring & Mode DeX (`1920x1080`)** di Windows — dilengkapi **Wireless Debugging QR Auto-Pairing**, kontrol FPS (`30–144`), dan **engine audio routing kustom `auto:dex`** (suara aplikasi di DeX → Laptop, suara aplikasi di layar HP → tetap di HP).

## Fitur Utama
- **Mode DeX (`1920x1080/240`) & Mirror Layar HP** dalam satu jendela.
- **Audio Routing Kustom (`off` / `laptop` / `both` / `auto:dex`):**
  - **`auto:dex`** otomatis mendeteksi aplikasi yang aktif di virtual display DeX dan mengalihkan suaranya ke laptop **tanpa bocor ke speaker HP**, sementara aplikasi di layar normal HP (mis. TikTok) tetap berbunyi di HP saja.
  - Tanpa file spam log dan dengan debounce `800ms` saat alt-tab.
- **Sambungkan via Kode QR (Wireless Debugging):** memantau `_adb-tls-pairing._tcp` → otomatis `adb pair` → otomatis `adb connect`.
- **Kontrol FPS (`30–144`):** sesuaikan dengan kemampuan jaringan USB maupun Wi-Fi 5 GHz.
- **Ringan & Bilingual (`EN | ID`):** antarmuka Dark/Light theme bersih, hemat RAM, dan cek update otomatis dari GitHub Releases.

## Kebutuhan Sistem
- **Windows 10/11 (64-bit)**
- **Python 3.10+** (`pip install pillow qrcode`)
- **Android 10+** (untuk fitur `auto:dex` / audio playback capture: **Android 13+**)
- **`adb` & `scrcpy-server`** kustom sudah disertakan di paket release.

## Cara Install
1. Clone repository atau unduh dari **Releases**:
   ```powershell
   git clone https://github.com/raxixi/RapScrcpy.git
   cd RapScrcpy
   ```
2. Pasang dependensi Python:
   ```powershell
   pip install pillow qrcode
   ```
3. Jalankan aplikasi:
   ```powershell
   pythonw scrcpy_gui.pyw
   ```
   *(Atau gunakan shortcut `.bat` untuk langsung membuka `InfinixDeX (USB)` / `InfinixDeX (Wi-Fi)`.)*

## Setup Awal
1. Di **HP Android**, buka **Pengaturan → Tentang Ponsel → Ketuk Nomor Build 7×** untuk mengaktifkan **Opsi Pengembang**.
2. Aktifkan **Debugging USB** (atau **Debugging Nirkabel** untuk mode Wi-Fi).
3. Pilih salah satu cara koneksi:
   - **Kabel USB:** colok kabel data ke laptop → setujui **Allow USB debugging** di HP.
   - **Kode QR (Wi-Fi):** buka **Debugging Nirkabel → Sambungkan perangkat dengan kode QR** di HP → klik **`Sambungkan via Kode QR`** di `RapScrcpy` → pindai QR → laptop otomatis melakukan `adb pair` & `adb connect`.
   - **PIN 6-Digit:** klik **`Pairing Nirkabel`** lalu masukkan IP, Port Pairing, dan PIN.

## Alur Pakai (Workflow)
1. Buka **`RapScrcpy`** (`pythonw scrcpy_gui.pyw`).
2. Pastikan perangkat terdeteksi (indikator hijau).
3. Pilih mode & kualitas:
   - Centang **`Mode DeX (1080p)`** untuk desktop virtual terpisah.
   - Atur **`FPS`** (`60` untuk Wi-Fi stabil, `120–144` untuk USB).
   - Atur **`Audio:`** → pilih **`auto:dex`** agar suara DeX hanya keluar di laptop dan suara aplikasi HP tetap di HP.
4. Klik **`Mulai`** — jendela `RapScrcpy` langsung terbuka.
5. Untuk **mengakhiri & mematikan virtual display DeX**, cukup tutup jendela mirroring (`X`).

## Ekosistem R4x
- Desktop Client: [RapScrcpy (`R4xDesk`)](https://github.com/raxixi/RapScrcpy)
- Android TV / STB Receiver: [R4xCast](https://github.com/raxixi/R4xCast)
- Virtual Controller: [R4xPad](https://github.com/raxixi/R4xPad)
- Portofolio: [raxixi.loc.cc](https://raxixi.loc.cc)
