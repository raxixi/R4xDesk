# R4xDesk

[![License: Apache-2.0](https://img.shields.io/badge/License-Apache--2.0-blue.svg)](LICENSE.txt)
[![Platform: Windows 10/11](https://img.shields.io/badge/Platform-Windows%2010%2F11%20x64-0078D4.svg)](#system-requirements)
[![Android: 10+ (13+ for auto:dex)](https://img.shields.io/badge/Android-10%2B%20(13%2B%20auto%3Adex)-3DDC84.svg)](#system-requirements)

A lightweight Windows desktop GUI for **Android screen mirroring and 1080p DeX mode**, featuring **QR Wireless Debugging auto-pairing**, tunable FPS (`30–144`), and **`auto:dex` per-display audio routing** (apps running inside the virtual DeX display play on your PC, while apps on the phone screen stay on the phone).

> **Bilingual summary:** *Desktop GUI ringan untuk Android Screen Mirroring & Mode DeX (`1920x1080`) di Windows — dilengkapi pairing QR otomatis, kontrol FPS `30–144`, dan routing audio `auto:dex`.*

---

## Key Features

- **DeX Mode (`1920x1080/240`), Dual Monitor (2nd Virtual Display) & Phone Mirroring:**
  - Run a virtual DeX desktop alongside your phone screen, or check **Dual Monitor (2nd Display)** to launch a second independent `1920x1080/240` window (`R4xDesk DeX #2`, `--no-audio` to prevent duplicate audio, `10M` Wi-Fi / `14M` USB bitrate).
- **Custom Audio Routing (`off` / `laptop` / `both` / `auto:dex`):**
  - `auto:dex` automatically detects the active app inside the virtual DeX display and routes its audio to the PC **without leaking to the phone speaker**, while apps on the primary phone screen stay on the phone.
  - Zero log-file spam, with an `800ms` debounce during rapid alt-tabbing.
- **QR Code Wireless Debugging:** listens for `_adb-tls-pairing._tcp`, automatically executes `adb pair`, then runs `adb connect`.
- **6-Digit PIN Pairing Fallback:** connect manually by IP, pairing port, and PIN when mDNS is unavailable.
- **Tunable Frame Rate (`30–144 FPS`):** `60` recommended for stable 5 GHz Wi-Fi, `120–144` over USB.
- **Lightweight Bilingual UI (`EN | ID`):** clean Dark/Light theme, minimal RAM usage, and GitHub Releases update checker.

---

## Architecture

```text
+-------------------+      USB / Wi-Fi 5 GHz (TLS)      +------------------------+
|   R4xDesk (Win)   | <-------------------------------> |   Android 10+ / 13+    |
|  scrcpy_gui.pyw   |   _adb-tls-pairing._tcp (QR)      |  scrcpy-server (custom)|
|  EN/ID GUI + mDNS |   video stream (30-144 FPS)       |  virtual display (DeX) |
|  auto:dex control |   per-UID audio capture (13+)     |  primary screen audio  |
+-------------------+                                   +------------------------+
```

---

## System Requirements

- **OS:** Windows 10/11 (64-bit)
- **Runtime:** Python `3.10+` (`pip install pillow qrcode`)
- **Android:** Android `10+` (`Android 13+` required for `auto:dex` / audio playback capture)
- **Binaries:** custom `adb` and `scrcpy-server` are bundled in release packages.

---

## Installation

```powershell
git clone https://github.com/raxixi/R4xDesk.git
cd R4xDesk
pip install pillow qrcode
pythonw scrcpy_gui.pyw
```

*(You can also launch directly via the included `.bat` / `scrcpy-noconsole.vbs` helpers.)*

---

## Quick Start

1. On your **Android device**, go to **Settings → About Phone → tap Build Number 7×** to enable **Developer Options**.
2. Enable **USB Debugging** (or **Wireless Debugging** for Wi-Fi mode).
3. Connect using one of three methods:
   - **USB Cable:** plug in and approve **Allow USB debugging**.
   - **QR Code (Wi-Fi):** open **Wireless Debugging → Pair device with QR code** on your phone, click **Connect via QR** in `R4xDesk`, and scan.
   - **6-Digit PIN:** click **Wireless Pairing** and enter the IP, pairing port, and PIN.
4. In `R4xDesk`:
   - Wait for the green connected indicator.
   - Check **DeX Mode (1080p)** for a separate virtual desktop *(and optionally **Dual Monitor (2nd Display)** to open a second 1080p virtual screen)*.
   - Set **FPS** (`60` for Wi-Fi, `120–144` for USB).
   - Set **Audio** to **`auto:dex`**.
   - Click **Start**.
5. Close the mirroring window (`X`) to cleanly stop mirroring and tear down the virtual display.

---

## Security & Privacy

- Local-first design: **no cloud relay, no telemetry, no user accounts required**.
- Wireless pairing runs strictly over your local LAN using standard Android ADB TLS pairing.
- Open source under **Apache-2.0**.

---

## Roadmap

- Expanded automated checks for ADB pairing and audio-routing state transitions.
- Documented troubleshooting guide for OEM-specific virtual display quirks.
- Tighter integration with `R4xCast` (Android TV / STB receiver) and `R4xPad` (virtual controller).

---

## R4X Ecosystem

- **Desktop Client:** [R4xDesk](https://github.com/raxixi/R4xDesk) (`Apache-2.0`)
- **Android TV / STB Receiver:** [R4xCast](https://github.com/raxixi/R4xCast) (`Apache-2.0`)
- **Virtual Controller:** [R4xPad](https://github.com/raxixi/R4xPad) (`Apache-2.0`)
- **Portfolio & Pitch:** [raxixi.loc.cc/pitch/](https://raxixi.loc.cc/pitch/)

---

## License

Licensed under the [Apache License 2.0](LICENSE.txt). Copyright © 2026–2027 R4X (`raxixi`).
