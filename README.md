# RapScrcpy

Clean, open-source desktop GUI launcher for **scrcpy** with **Wireless/USB**, **mDNS auto-connect**, **QR Connect**, **Quick Tools**, **EN/ID UI**, **GitHub Update Checker**, and **Desktop / DeX Mode (1080p)**.

> Made by **[@raxixi](https://github.com/raxixi)** · Repo: **[raxixi/RapScrcpy](https://github.com/raxixi/RapScrcpy)**

## Features
- **Desktop / DeX Mode (1080p)** (`--new-display=1920x1080/240`, `-K -M -G`) with auto presets:
  - **Wi-Fi:** `8M` bitrate · `60 fps` · `128k` audio
  - **USB:** `16M` bitrate · `144 fps` · `256k` audio
- **Phone Mirror Mode** with low-latency H.264 presets
- **Wireless ADB**: auto-scan, manual IP, mDNS discovery, pairing dialog & one-click `USB -> TCP/IP 5555`
- **EN / ID Language Switcher** (persisted in `lang.cfg`)
- **Dark / Light Theme** (persisted in `theme.cfg`)
- **Check Update** via GitHub Releases API (`raxixi/RapScrcpy`)

## Requirements
- Python 3.8+ (Tkinter included on Windows)
- `scrcpy` v3+ & `adb` (placed in the same folder or available on `PATH`)
- Python packages: `pip install psutil qrcode pillow`

## Android Setup for Desktop / DeX Mode
In **Developer Options**:
1. Enable **USB debugging** (and **Wireless debugging** for Wi-Fi).
2. Under **Window Management**, enable:
   - **Force activities to be resizable**
   - **Enable non-resizable in multi window**

## Run
```bash
pythonw scrcpy_gui.pyw
```

## License
See `LICENSE.txt`.
