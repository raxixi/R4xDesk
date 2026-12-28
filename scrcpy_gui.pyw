import os
import sys
import subprocess
import threading
import json
import urllib.request
import webbrowser
import time
import socket
import random
import string
import tkinter as tk
from tkinter import messagebox, ttk
import re
import psutil
import concurrent.futures
import qrcode
from PIL import Image, ImageTk

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
APP_VERSION = "1.0.0"
GITHUB_OWNER = "raxixi"
GITHUB_REPO = "raxixi/RapScrcpy"
GITHUB_URL = "https://github.com/raxixi/RapScrcpy"
GITHUB_PROFILE_URL = "https://github.com/raxixi"
GITHUB_RELEASES_API = "https://api.github.com/repos/raxixi/RapScrcpy/releases/latest"
ADB_BIN = os.path.join(BASE_DIR, "adb.exe")
SCRCPY_BIN = os.path.join(BASE_DIR, "scrcpy.exe")

# Palet Warna: Cyberpunk Obsidian Dark (Default) & Clean Light
THEMES = {
    "dark": {
        "name": "dark",
        "toggle_label": "Light",
        "BG_APP": "#0B0D12",        # Graphite Dark Canvas
        "BG_CARD": "#12151C",       # Clean Elevated Card
        "BD_CARD": "#222733",       # Subtle Hairline Border
        "BD_CARD_DARK": "#2E3545",  # Subtle Accent Border
        "TXT_BLACK": "#F8FAFC",     # Crisp White Headings
        "TXT_DARK": "#E2E8F0",      # Bright Slate Body
        "TXT_MUTED": "#94A3B8",     # Cool Slate Subtitle
        "TXT_DIM": "#64748B",       # Dim Caption
        "BG_INPUT": "#0B0F19",      # Deep Field Input
        "BD_INPUT": "#2E3B52",      # Input Border
        "HERO_BG": "#2F6FEB",       # Clean Primary Blue
        "HERO_HOVER": "#2459C7",
        "HERO_FG": "#FFFFFF",
        "BTN_OUTLINE_BG": "#1E293B",
        "BTN_OUTLINE_HOVER": "#334155",
        "BTN_OUTLINE_FG": "#F8FAFC",
        "BTN_OUTLINE_BD": "#2E3B52",
        "BADGE_BG": "#1E293B",
        "BADGE_FG": "#38BDF8",
        "BADGE_TEXT": "DARK",
        "GPU_BG": "#064E3B",
        "GPU_FG": "#34D399",
        "PILL_ACTIVE_BG": "#064E3B",
        "PILL_ACTIVE_FG": "#34D399",
        "PILL_IDLE_BG": "#1E293B",
        "PILL_IDLE_FG": "#94A3B8",
        "STATUS_CONNECTED_FG": "#34D399",
        "STATUS_DISCONNECTED_FG": "#F87171",
        "STATUS_UNAUTH_FG": "#FBBF24",
        "COMBO_FIELD": "#0B0F19",
        "COMBO_BG": "#1E293B",
        "COMBO_FG": "#FFFFFF",
        "COMBO_SELECT": "#1E293B",
        "COMBO_ARROW": "#38BDF8",
        "TITLE_RAP": "#F8FAFC",
        "TITLE_SCRCPY": "#7D8590",
        "STOP_BG": "#1E293B",
        "STOP_FG": "#F87171",
        "STOP_HOVER": "#450A0A",
        "STOP_BD": "#7F1D1D",
        "TELEM_BG": "#0B0F19",
        "TELEM_FG": "#38BDF8",
        "TELEM_LAT_FG": "#34D399",
    },
    "light": {
        "name": "light",
        "toggle_label": "Dark",
        "BG_APP": "#F8FAFC",        # Slate 50 Canvas
        "BG_CARD": "#FFFFFF",       # Pure White Card
        "BD_CARD": "#E2E8F0",       # Slate 200 Border
        "BD_CARD_DARK": "#CBD5E1",  # Slate 300 Border
        "TXT_BLACK": "#09090B",     # Neutral 950 High-Contrast
        "TXT_DARK": "#18181B",      # Neutral 900 Body
        "TXT_MUTED": "#71717A",     # Neutral 500 Subtitle
        "TXT_DIM": "#A1A1AA",       # Neutral 400 Caption
        "BG_INPUT": "#FFFFFF",      # Pure White Field Input
        "BD_INPUT": "#D4D4D8",      # Light Border
        "HERO_BG": "#09090B",       # Solid Black Vercel Button
        "HERO_HOVER": "#27272A",
        "HERO_FG": "#FFFFFF",
        "BTN_OUTLINE_BG": "#FFFFFF",
        "BTN_OUTLINE_HOVER": "#F4F4F5",
        "BTN_OUTLINE_FG": "#09090B",
        "BTN_OUTLINE_BD": "#CBD5E1",
        "BADGE_BG": "#FFFFFF",
        "BADGE_FG": "#09090B",
        "BADGE_TEXT": "LIGHT",
        "GPU_BG": "#F0FDF4",
        "GPU_FG": "#166534",
        "PILL_ACTIVE_BG": "#F0FDF4",
        "PILL_ACTIVE_FG": "#166534",
        "PILL_IDLE_BG": "#F8FAFC",
        "PILL_IDLE_FG": "#71717A",
        "STATUS_CONNECTED_FG": "#166534",
        "STATUS_DISCONNECTED_FG": "#DC2626",
        "STATUS_UNAUTH_FG": "#B45309",
        "COMBO_FIELD": "#FFFFFF",
        "COMBO_BG": "#F4F4F5",
        "COMBO_FG": "#09090B",
        "COMBO_SELECT": "#E2E8F0",
        "COMBO_ARROW": "#09090B",
        "TITLE_RAP": "#09090B",
        "TITLE_SCRCPY": "#71717A",
        "STOP_BG": "#FFFFFF",
        "STOP_FG": "#DC2626",
        "STOP_HOVER": "#FEF2F2",
        "STOP_BD": "#FECACA",
        "TELEM_BG": "#F8FAFC",
        "TELEM_FG": "#18181B",
        "TELEM_LAT_FG": "#09090B",
    }
}

LANG_CFG_FILE = os.path.join(BASE_DIR, "lang.cfg")
I18N = {
    "en": {
        "lang_toggle": "ID",
        "subtitle": "Android Screen Mirroring & Wireless Control",
        "fs_enter": "Fullscreen (F11)",
        "fs_exit": "Exit Fullscreen (F11)",
        "hw_badge": "HW Decode · D3D11VA",
        "wireless_hdr": "WIRELESS CONNECTION",
        "qr_btn": "Connect via QR Code",
        "scan_btn": "Scan & Connect Devices (Wi-Fi)",
        "pair_btn": "Wireless Pairing",
        "tcpip_btn": "USB to TCP/IP",
        "disconnect_btn": "Disconnect",
        "preset_ultra": "Low Latency (1024px · 3M · 0ms buffer)",
        "preset_720": "Balanced HD (1280px · 4M · 0ms buffer)",
        "preset_1080": "Full HD (1600px · 6M · 0ms buffer)",
        "game_cb": "Keyboard Input Mapping (WASD / Arrows)",
        "off_cb": "Turn Screen Off",
        "dex_cb": "Desktop Mode (1080p)",
        "full_cb": "Fullscreen",
        "ratio_fit": "Fit 16:9",
        "ratio_reset": "Reset Ratio",
        "prof_race": "Racing Preset (A/D)",
        "prof_wasd": "WASD / UHID",
        "race_desc": "Racing Preset active: A = Drift · D = Nitro · Left/Right = Steer",
        "wasd_desc": "WASD / UHID active: standard keyboard and jump input",
        "ready": "Ready.",
        "unauth_badge": "UNAUTHORIZED ON DEVICE",
        "unauth_sub": "Unlock your Android phone and approve USB debugging.",
        "scanning": "Scanning mDNS and local Wi-Fi subnet...",
        "open_all": "OPEN ALL ({n} devices)",
        "qr_title": "Connect via QR Code - RapScrcpy",
        "qr_tab_web": "Browser Remote (:5000)",
        "qr_hint": "Scan this QR code with your Android camera or browser to open the remote session.",
        "check_update": "Check Update",
        "checking_update": "Checking GitHub for updates...",
        "update_avail_title": "Update Available",
        "update_latest_title": "Up to Date",
        "update_err_title": "Update Check Failed",
        "open_github": "Open GitHub",
        "visit_profile": "More by @raxixi",
        "star_note": "If RapScrcpy helps you, consider starring the repo on GitHub.",
    },
    "id": {
        "lang_toggle": "EN",
        "subtitle": "Mirroring Layar Android & Kontrol Nirkabel",
        "fs_enter": "Layar Penuh (F11)",
        "fs_exit": "Keluar Layar Penuh (F11)",
        "hw_badge": "HW Decode · D3D11VA",
        "wireless_hdr": "KONEKSI NIRKABEL",
        "qr_btn": "Sambungkan via Kode QR",
        "scan_btn": "Pindai & Sambungkan (Wi-Fi)",
        "pair_btn": "Pairing Nirkabel",
        "tcpip_btn": "USB ke TCP/IP",
        "disconnect_btn": "Putuskan",
        "preset_ultra": "Latensi Rendah (1024px · 3M · 0ms)",
        "preset_720": "HD Seimbang (1280px · 4M · 0ms)",
        "preset_1080": "Full HD (1600px · 6M · 0ms)",
        "game_cb": "Pemetaan Keyboard Game (WASD / Panah)",
        "off_cb": "Matikan Layar HP",
        "dex_cb": "Mode Desktop (1080p)",
        "full_cb": "Layar Penuh",
        "ratio_fit": "Rasio 16:9",
        "ratio_reset": "Reset Rasio",
        "prof_race": "Preset Balap (A/D)",
        "prof_wasd": "WASD / UHID",
        "race_desc": "Preset Balap aktif: A = Drift · D = Nitro · Kiri/Kanan = Kemudi",
        "wasd_desc": "WASD / UHID aktif: kontrol keyboard standar",
        "ready": "Siap digunakan.",
        "unauth_badge": "MENUNGGU IZIN PERANGKAT",
        "unauth_sub": "Buka kunci layar HP Android lalu setujui dialog USB debugging.",
        "scanning": "Memindai mDNS dan jaringan Wi-Fi lokal...",
        "open_all": "BUKA SEMUA ({n} perangkat)",
        "qr_title": "Sambungkan via Kode QR - RapScrcpy",
        "qr_tab_web": "Remote Browser (:5000)",
        "qr_hint": "Pindai kode QR ini dari kamera atau browser HP Android untuk membuka sesi remote.",
        "check_update": "Cek Update",
        "checking_update": "Memeriksa pembaruan di GitHub...",
        "update_avail_title": "Pembaruan Tersedia",
        "update_latest_title": "Sudah Versi Terbaru",
        "update_err_title": "Gagal Cek Update",
        "open_github": "Buka GitHub",
        "visit_profile": "Proyek lain @raxixi",
        "star_note": "Jika RapScrcpy membantu, dukung dengan star di GitHub.",
    },
}

def load_saved_lang():
    if os.path.exists(LANG_CFG_FILE):
        try:
            val = open(LANG_CFG_FILE, "r", encoding="utf-8").read().strip().lower()
            if val in I18N:
                return val
        except Exception:
            pass
    return "en"

THEME_CFG_FILE = os.path.join(BASE_DIR, "theme.cfg")
def load_saved_theme():
    if os.path.exists(THEME_CFG_FILE):
        try:
            with open(THEME_CFG_FILE, "r", encoding="utf-8") as f:
                val = f.read().strip().lower()
                if val in THEMES:
                    return val
        except Exception:
            pass
    return "dark"

CURRENT_THEME = load_saved_theme()
T = THEMES[CURRENT_THEME]

BG_APP = T["BG_APP"]
BG_CARD = T["BG_CARD"]
BD_CARD = T["BD_CARD"]
BD_CARD_DARK = T["BD_CARD_DARK"]
TXT_BLACK = T["TXT_BLACK"]
TXT_DARK = T["TXT_DARK"]
TXT_MUTED = T["TXT_MUTED"]
TXT_DIM = T["TXT_DIM"]
BG_INPUT = T["BG_INPUT"]
BD_INPUT = T["BD_INPUT"]

def update_global_palette(theme_name):
    global BG_APP, BG_CARD, BD_CARD, BD_CARD_DARK, TXT_BLACK, TXT_DARK, TXT_MUTED, TXT_DIM, BG_INPUT, BD_INPUT, CURRENT_THEME, T
    CURRENT_THEME = theme_name
    T = THEMES[theme_name]
    BG_APP = T["BG_APP"]
    BG_CARD = T["BG_CARD"]
    BD_CARD = T["BD_CARD"]
    BD_CARD_DARK = T["BD_CARD_DARK"]
    TXT_BLACK = T["TXT_BLACK"]
    TXT_DARK = T["TXT_DARK"]
    TXT_MUTED = T["TXT_MUTED"]
    TXT_DIM = T["TXT_DIM"]
    BG_INPUT = T["BG_INPUT"]
    BD_INPUT = T["BD_INPUT"]

def get_local_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(('8.8.8.8', 80))
        ip = s.getsockname()[0]
    except Exception:
        ip = '192.168.1.2'
    finally:
        s.close()
    return ip

class FlatOutlineButton(tk.Button):
    def __init__(self, master, **kwargs):
        opts = {
            "bg": T["BTN_OUTLINE_BG"],
            "fg": T["BTN_OUTLINE_FG"],
            "relief": "solid",
            "bd": 1,
            "cursor": "hand2",
            "font": ("Segoe UI", 9, "bold"),
            "highlightthickness": 0,
        }
        hover_bg = kwargs.pop("hover_bg", T["BTN_OUTLINE_HOVER"])
        border_col = kwargs.pop("border_col", T["BTN_OUTLINE_BD"])
        opts.update(kwargs)
        
        super().__init__(master, activebackground=hover_bg, activeforeground=opts.get("fg", T["BTN_OUTLINE_FG"]), **opts)
        
        self.default_bg = opts["bg"]
        self.hover_bg = hover_bg
        self.configure(highlightbackground=border_col)
        self.bind("<Enter>", lambda e: self.configure(bg=self.hover_bg))
        self.bind("<Leave>", lambda e: self.configure(bg=self.default_bg))

class SolidHeroButton(tk.Button):
    def __init__(self, master, **kwargs):
        opts = {
            "bg": T["HERO_BG"],
            "fg": T["HERO_FG"],
            "relief": "flat",
            "bd": 0,
            "cursor": "hand2",
            "font": ("Segoe UI", 10, "bold"),
            "highlightthickness": 0,
        }
        hover_bg = kwargs.pop("hover_bg", T["HERO_HOVER"])
        opts.update(kwargs)
        
        super().__init__(master, activebackground=hover_bg, activeforeground=opts.get("fg", T["HERO_FG"]), **opts)
        
        self.default_bg = opts["bg"]
        self.hover_bg = hover_bg
        self.bind("<Enter>", lambda e: self.configure(bg=self.hover_bg))
        self.bind("<Leave>", lambda e: self.configure(bg=self.default_bg))

class ScrcpyMinimalistApp(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("RapScrcpy - Android Display & Device Manager")
        self.geometry("980x640")
        self.resizable(True, True)
        self.minsize(880, 560)

        self.is_fullscreen = False
        self.bind("<F11>", self.toggle_fullscreen)
        self.bind("<Escape>", self.exit_fullscreen)

        ico_path = os.path.join(BASE_DIR, "rapscrcpy_icon.ico")
        if os.path.exists(ico_path):
            try:
                self.iconbitmap(ico_path)
            except Exception:
                pass

        self.theme_name = load_saved_theme()
        self.theme = THEMES[self.theme_name]
        update_global_palette(self.theme_name)

        # Persistent user preferences & state
        self.connected_devices = []
        self.unauth_devices = []
        self.prev_device_count = 0
        self.locked_device_id = None
        self.locked_device_model = None
        self.is_monitoring = True
        self._scrcpy_proc = None

        # Default Preset: Ultra Realtime Zero-Lag (Zero-Buffer, Paling Responsif)
        self.preset_var = tk.StringVar(value="ultra")
        self.var_game_mode = tk.BooleanVar(value=True)
        self.var_audio = tk.BooleanVar(value=False)
        self.var_always_on_top = tk.BooleanVar(value=True)
        self.var_turn_screen_off = tk.BooleanVar(value=False)
        self.var_fullscreen = tk.BooleanVar(value=False)
        self.var_stretched = tk.BooleanVar(value=True)
        self.var_auto_open = tk.BooleanVar(value=False)
        self.var_dex_mode = tk.BooleanVar(value=False)
        if not hasattr(self, "game_profile_var"):
            self.game_profile_var = tk.StringVar(value="asphalt")

        # Build full UI
        self.lang = load_saved_lang()
        self._build_full_ui()

        # Clean Exit Protocol (Anti-Freeze & Anti-Ghost Process)
        self.protocol("WM_DELETE_WINDOW", self.on_close)

        # Watchdog status ADB (Ringan & Hemat CPU)
        self.watchdog_thread = threading.Thread(target=self._watchdog_loop, daemon=True)
        self.watchdog_thread.start()

        # Native Keyboard Game Controller Thread (WASD / Panah / Drift / Nitro)
        self.keymapper_thread = threading.Thread(target=self._game_keymapper_loop, daemon=True)
        self.keymapper_thread.start()

    def on_close(self):
        self.is_monitoring = False
        try:
            self.destroy()
        except Exception:
            pass
        try:
            subprocess.run(["taskkill", "/F", "/IM", "scrcpy.exe"], capture_output=True, creationflags=subprocess.CREATE_NO_WINDOW)
        except Exception:
            pass
        os._exit(0)

    def _setup_ttk_styles(self):
        t = self.theme
        style = ttk.Style()
        try:
            style.theme_use('clam')
        except Exception:
            pass
        style.configure('TCombobox',
            fieldbackground=t["COMBO_FIELD"],
            background=t["COMBO_BG"],
            foreground=t["COMBO_FG"],
            darkcolor=t["BD_CARD"],
            lightcolor=t["BD_CARD"],
            bordercolor=t["BD_CARD_DARK"],
            arrowcolor=t["COMBO_ARROW"]
        )
        style.map('TCombobox',
            fieldbackground=[('readonly', t["COMBO_FIELD"])],
            foreground=[('readonly', t["COMBO_FG"])],
            selectbackground=[('readonly', t["COMBO_SELECT"])],
            selectforeground=[('readonly', t["COMBO_ARROW"])]
        )

    def _build_full_ui(self):
        for w in self.winfo_children():
            w.destroy()

        t = self.theme
        self.configure(bg=t["BG_APP"])
        self._setup_ttk_styles()

        self._build_header()

        # 2-Column Responsive Dashboard
        body = tk.Frame(self, bg=t["BG_APP"])
        body.pack(fill="both", expand=True, padx=22, pady=(0, 4))

        col_left = tk.Frame(body, bg=t["BG_APP"])
        col_left.pack(side="left", fill="both", expand=True, padx=(0, 7))

        col_right = tk.Frame(body, bg=t["BG_APP"])
        col_right.pack(side="right", fill="both", expand=True, padx=(7, 0))

        # Kolom Kiri
        self._build_card_device(col_left)
        self._build_card_mirror(col_left)
        self._build_card_wireless(col_left)

        # Kolom Kanan
        self._build_card_settings(col_right)
        self._build_card_quick_tools(col_right)

        self._build_footer()
        self.check_device_status()

    def tr(self, key, **kw):
        pack = I18N.get(getattr(self, "lang", "en"), I18N["en"])
        s = pack.get(key, I18N["en"].get(key, key))
        return s.format(**kw) if kw else s

    def toggle_lang(self):
        self.lang = "id" if getattr(self, "lang", "en") == "en" else "en"
        try:
            with open(LANG_CFG_FILE, "w", encoding="utf-8") as f:
                f.write(self.lang)
        except Exception:
            pass
        for w in self.winfo_children():
            w.destroy()
        self._setup_ttk_styles()
        self._build_full_ui()
        self.check_device_status()

    def toggle_theme(self):
        self.theme_name = "light" if self.theme_name == "dark" else "dark"
        self.theme = THEMES[self.theme_name]
        update_global_palette(self.theme_name)
        try:
            with open(THEME_CFG_FILE, "w", encoding="utf-8") as f:
                f.write(self.theme_name)
        except Exception:
            pass
        self._build_full_ui()
        self.log(f"Tema dialihkan ke {self.theme_name.upper()} MODE!")

    def toggle_fullscreen(self, event=None):
        self.is_fullscreen = not getattr(self, "is_fullscreen", False)
        self.attributes("-fullscreen", self.is_fullscreen)
        if hasattr(self, "btn_fullscreen") and self.btn_fullscreen.winfo_exists():
            if self.is_fullscreen:
                self.btn_fullscreen.configure(text=self.tr("fs_exit"))
                self.log("Mode Layar Penuh (Fullscreen) AKTIF. Tekan F11 atau Esc untuk keluar.")
            else:
                self.btn_fullscreen.configure(text=self.tr("fs_enter"))
                self.log("Kembali ke ukuran jendela standar.")

    def exit_fullscreen(self, event=None):
        if getattr(self, "is_fullscreen", False):
            self.is_fullscreen = False
            self.attributes("-fullscreen", False)
            if hasattr(self, "btn_fullscreen") and self.btn_fullscreen.winfo_exists():
                self.btn_fullscreen.configure(text=self.tr("fs_enter"))
            self.log("Keluar dari Layar Penuh (Fullscreen).")

    def _build_header(self):
        t = self.theme
        header = tk.Frame(self, bg=t["BG_APP"])
        header.pack(fill="x", padx=22, pady=(10, 6))

        row1 = tk.Frame(header, bg=t["BG_APP"])
        row1.pack(fill="x")

        logo_png = os.path.join(BASE_DIR, "rapscrcpy_icon.png")
        if os.path.exists(logo_png):
            try:
                img = Image.open(logo_png).resize((36, 36), Image.Resampling.LANCZOS)
                self.logo_tk = ImageTk.PhotoImage(img)
                lbl_logo = tk.Label(row1, image=self.logo_tk, bg=t["BG_APP"])
                lbl_logo.pack(side="left", padx=(0, 10))
            except Exception:
                pass

        title_box = tk.Frame(row1, bg=t["BG_APP"])
        title_box.pack(side="left")

        title_row = tk.Frame(title_box, bg=t["BG_APP"])
        title_row.pack(anchor="w")

        tk.Label(title_row, text="RAP", font=("Segoe UI", 16, "bold"), fg=t["TITLE_RAP"], bg=t["BG_APP"]).pack(side="left")
        tk.Label(title_row, text="SCRCPY", font=("Segoe UI", 16, "bold"), fg=t["TITLE_SCRCPY"], bg=t["BG_APP"]).pack(side="left")

        badge = tk.Label(
            title_row, 
            text=t["BADGE_TEXT"], 
            font=("Segoe UI", 7, "bold"), 
            fg=t["BADGE_FG"], 
            bg=t["BADGE_BG"], 
            relief="solid", 
            bd=1, 
            padx=6, 
            pady=1
        )
        badge.pack(side="left", padx=(8, 0), pady=2)

        tk.Label(
            title_box, 
            text=self.tr("subtitle"), 
            font=("Segoe UI", 8), 
            fg=t["TXT_MUTED"], 
            bg=t["BG_APP"]
        ).pack(anchor="w")

        fs_text = self.tr("fs_exit") if getattr(self, "is_fullscreen", False) else self.tr("fs_enter")
        self.btn_fullscreen = FlatOutlineButton(
            row1,
            text=fs_text,
            font=("Segoe UI", 8, "bold"),
            padx=10,
            pady=4,
            command=self.toggle_fullscreen
        )
        self.btn_fullscreen.pack(side="right", padx=(8, 0), pady=4)

        btn_theme = FlatOutlineButton(
            row1,
            text=t["toggle_label"],
            font=("Segoe UI", 8, "bold"),
            padx=10,
            pady=4,
            command=self.toggle_theme
        )
        btn_theme.pack(side="right", padx=(8, 0), pady=4)
        btn_lang = FlatOutlineButton(row1, text=self.tr("lang_toggle"), font=("Segoe UI", 8, "bold"), padx=10, pady=4, command=self.toggle_lang)
        btn_lang.pack(side="right", padx=(8, 0), pady=4)

        gpu_badge = tk.Label(
            row1,
            text=self.tr("hw_badge"),
            font=("Segoe UI", 8, "bold"),
            fg=t["GPU_FG"],
            bg=t["GPU_BG"],
            relief="solid",
            bd=1,
            padx=10,
            pady=4
        )
        gpu_badge.pack(side="right", pady=4)

    def _build_card_device(self, parent=None):
        card = tk.Frame(parent or self, bg=BG_CARD, highlightbackground=BD_CARD, highlightthickness=1, padx=14, pady=8)
        card.pack(fill="x", pady=(0, 6))

        row_top = tk.Frame(card, bg=BG_CARD)
        row_top.pack(fill="x")

        icon_box = tk.Label(
            row_top, 
            text="DEV", 
            font=("Segoe UI Emoji", 16), 
            bg=BG_APP, 
            relief="solid", 
            bd=1, 
            padx=7, 
            pady=3
        )
        icon_box.pack(side="left", padx=(0, 10))

        info_box = tk.Frame(row_top, bg=BG_CARD)
        info_box.pack(side="left", fill="both", expand=True)

        self.device_combo = ttk.Combobox(info_box, font=("Segoe UI", 10, "bold"), state="readonly")
        self.device_combo.pack(fill="x", pady=(0, 2))
        self.device_combo.bind("<<ComboboxSelected>>", self._on_device_selected)

        self.lbl_dev_badge = tk.Label(
            info_box, 
            text="DISCONNECTED", 
            font=("Segoe UI", 8, "bold"), 
            fg="#F87171", 
            bg=BG_CARD
        )
        self.lbl_dev_badge.pack(anchor="w")

        self.lbl_dev_sub = tk.Label(
            info_box, 
            text="", 
            font=("Segoe UI", 8), 
            fg=TXT_MUTED, 
            bg=BG_CARD
        )
        self.lbl_dev_sub.pack(anchor="w")

        # Baris Serial ID + Salin ID + Putuskan
        id_row = tk.Frame(card, bg=BG_CARD)
        id_row.pack(fill="x", pady=(4, 0))

        self.lbl_dev_id = tk.Label(
            id_row, 
            text="-", 
            font=("Consolas", 8), 
            fg=TXT_MUTED, 
            bg=BG_APP, 
            relief="solid", 
            bd=1, 
            padx=8, 
            pady=2, 
            anchor="w"
        )
        self.lbl_dev_id.pack(side="left", fill="x", expand=True, padx=(0, 6))

        btn_copy = FlatOutlineButton(
            id_row, 
            text="Salin ID", 
            font=("Segoe UI", 8), 
            padx=8, 
            pady=2, 
            command=self.copy_device_id
        )
        btn_copy.pack(side="right")

        btn_disc = FlatOutlineButton(
            id_row, 
            text=self.tr("disconnect_btn"), 
            bg="#1E293B",
            fg="#F87171",
            hover_bg="#450A0A",
            border_col="#7F1D1D",
            font=("Segoe UI", 8, "bold"), 
            padx=8, 
            pady=2, 
            command=self.disconnect_device
        )
        btn_disc.pack(side="right", padx=(0, 4))

        # Telemetry stats
        telem = tk.Frame(card, bg=BG_CARD)
        telem.pack(fill="x", pady=(4, 0))

        tk.Label(telem, text="Status:", font=("Segoe UI", 8, "bold"), fg=TXT_BLACK, bg=BG_CARD).pack(side="left", padx=(0, 6))

        self.lbl_ram = tk.Label(telem, text="RAM ~45MB", font=("Consolas", 8), fg="#38BDF8", bg="#0B0F19", relief="solid", bd=1, padx=6, pady=1)
        self.lbl_ram.pack(side="left", padx=(0, 4))

        self.lbl_cpu = tk.Label(telem, text="CPU < 1%", font=("Consolas", 8), fg="#38BDF8", bg="#0B0F19", relief="solid", bd=1, padx=6, pady=1)
        self.lbl_cpu.pack(side="left", padx=(0, 4))

        self.lbl_lat = tk.Label(telem, text="Sub-15ms Realtime", font=("Consolas", 8, "bold"), fg="#34D399", bg="#0B0F19", relief="solid", bd=1, padx=6, pady=1)
        self.lbl_lat.pack(side="left")

    def _build_card_mirror(self, parent=None):
        card = tk.Frame(parent or self, bg=BG_CARD, highlightbackground=BD_CARD, highlightthickness=1, padx=14, pady=8)
        card.pack(fill="x", pady=(0, 6))

        top_r = tk.Frame(card, bg=BG_CARD)
        top_r.pack(fill="x", pady=(0, 6))

        tk.Label(top_r, text="KONTROL UTAMA SCREEN MIRRORING", font=("Segoe UI", 8, "bold"), fg=TXT_MUTED, bg=BG_CARD).pack(side="left")

        self.lbl_mirror_pill = tk.Label(
            top_r, 
            text="Siaga", 
            font=("Segoe UI", 8, "bold"), 
            fg=TXT_MUTED, 
            bg=BG_APP, 
            relief="solid", 
            bd=1, 
            padx=8, 
            pady=1
        )
        self.lbl_mirror_pill.pack(side="right")

        # Buttons
        btn_row = tk.Frame(card, bg=BG_CARD)
        btn_row.pack(fill="x")

        self.btn_launch = SolidHeroButton(
            btn_row, 
            text="BUKA LAYAR HP (MIRROR)", 
            font=("Segoe UI", 10, "bold"), 
            pady=8, 
            command=self.launch_scrcpy
        )
        self.btn_launch.pack(side="left", fill="x", expand=True, padx=(0, 6))

        self.btn_stop = FlatOutlineButton(
            btn_row, 
            text="TUTUP", 
            bg="#1E293B", 
            fg="#F87171", 
            hover_bg="#450A0A", 
            border_col="#7F1D1D", 
            font=("Segoe UI", 9, "bold"), 
            padx=14, 
            pady=8, 
            command=self.stop_scrcpy
        )
        self.btn_stop.pack(side="right")

        cb = tk.Checkbutton(
            card, 
            text="Otomatis buka layar saat HP dicolok/tersambung", 
            variable=self.var_auto_open, 
            font=("Segoe UI", 8), 
            fg=TXT_DARK, 
            bg=BG_CARD, 
            activebackground=BG_CARD, 
            selectcolor=BG_CARD
        )
        cb.pack(anchor="w", pady=(6, 0))

    def _build_card_wireless(self, parent=None):
        card = tk.Frame(parent or self, bg=BG_CARD, highlightbackground=BD_CARD, highlightthickness=1, padx=14, pady=8)
        card.pack(fill="x")

        tk.Label(card, text=self.tr("wireless_hdr"), font=("Segoe UI", 8, "bold"), fg=TXT_MUTED, bg=BG_CARD).pack(anchor="w", pady=(0, 4))

        btn_qr = SolidHeroButton(
            card, 
            text=self.tr("qr_btn"), 
            font=("Segoe UI", 9, "bold"), 
            pady=7, 
            command=self.open_qr_connect_dialog
        )
        btn_qr.pack(fill="x", pady=(0, 4))

        btn_auto = SolidHeroButton(
            card, 
            text=self.tr("scan_btn"), 
            font=("Segoe UI", 8, "bold"), 
            pady=6, 
            command=self.auto_connect_wifi
        )
        btn_auto.pack(fill="x", pady=(0, 4))

        tools_row = tk.Frame(card, bg=BG_CARD)
        tools_row.pack(fill="x", pady=(0, 4))

        btn_pair = FlatOutlineButton(
            tools_row, 
            text=self.tr("pair_btn"), 
            font=("Segoe UI", 8, "bold"), 
            pady=4, 
            command=self.open_pair_dialog
        )
        btn_pair.pack(side="left", fill="x", expand=True, padx=(0, 3))

        btn_tcpip = FlatOutlineButton(
            tools_row, 
            text=self.tr("tcpip_btn"), 
            font=("Segoe UI", 8), 
            pady=4, 
            command=self.enable_tcpip_usb
        )
        btn_tcpip.pack(side="right", fill="x", expand=True, padx=(3, 0))

        # Row Input Manual IP
        ip_row = tk.Frame(card, bg=BG_CARD)
        ip_row.pack(fill="x")

        tk.Label(ip_row, text="Tambah IP:", font=("Segoe UI", 8, "bold"), fg=TXT_MUTED, bg=BG_CARD).pack(side="left", padx=(0, 4))

        self.ent_ip = tk.Entry(
            ip_row, 
            bg=BG_INPUT, 
            fg="#FFFFFF", 
            insertbackground="#38BDF8", 
            relief="solid", 
            bd=1, 
            font=("Consolas", 9, "bold")
        )
        self.ent_ip.pack(side="left", fill="x", expand=True, padx=(0, 4), ipady=2)

        btn_manual = FlatOutlineButton(
            ip_row, 
            text="Sambungkan", 
            font=("Segoe UI", 8, "bold"), 
            padx=8, 
            pady=2, 
            command=self.connect_manual_ip
        )
        btn_manual.pack(side="right")

    def _build_card_settings(self, parent=None):
        card = tk.Frame(parent or self, bg=BG_CARD, highlightbackground=BD_CARD, highlightthickness=1, padx=14, pady=8)
        card.pack(fill="x", pady=(0, 6))

        tk.Label(card, text="PENGATURAN PERFORMA & TAMPILAN", font=("Segoe UI", 8, "bold"), fg=TXT_MUTED, bg=BG_CARD).pack(anchor="w", pady=(0, 4))

        # Presets Zero-Buffer Bebas Delay
        r_ultra = tk.Radiobutton(
            card, 
            text=self.tr("preset_ultra"), 
            variable=self.preset_var, 
            value="ultra", 
            bg=BG_CARD, 
            fg=TXT_BLACK, 
            activebackground=BG_CARD, 
            selectcolor=BG_CARD, 
            font=("Segoe UI", 8, "bold")
        )
        r_ultra.pack(anchor="w")

        r_720 = tk.Radiobutton(
            card, 
            text=self.tr("preset_720"), 
            variable=self.preset_var, 
            value="720", 
            bg=BG_CARD, 
            fg=TXT_DARK, 
            activebackground=BG_CARD, 
            selectcolor=BG_CARD, 
            font=("Segoe UI", 8)
        )
        r_720.pack(anchor="w")

        r_1080 = tk.Radiobutton(
            card, 
            text=self.tr("preset_1080"), 
            variable=self.preset_var, 
            value="1080", 
            bg=BG_CARD, 
            fg=TXT_DARK, 
            activebackground=BG_CARD, 
            selectcolor=BG_CARD, 
            font=("Segoe UI", 8)
        )
        r_1080.pack(anchor="w")

        sw_row1 = tk.Frame(card, bg=BG_CARD)
        sw_row1.pack(fill="x", pady=(4, 2))

        cb_game = tk.Checkbutton(
            sw_row1, 
            text=self.tr("game_cb"), 
            variable=self.var_game_mode, 
            font=("Segoe UI", 8, "bold"), 
            fg="#34D399", 
            bg=BG_CARD, 
            activebackground=BG_CARD, 
            selectcolor=BG_CARD
        )
        cb_game.pack(side="left", padx=(0, 8))

        cb_audio = tk.Checkbutton(
            sw_row1, 
            text="Suara di Laptop", 
            variable=self.var_audio, 
            font=("Segoe UI", 8), 
            fg=TXT_DARK, 
            bg=BG_CARD, 
            activebackground=BG_CARD, 
            selectcolor=BG_CARD
        )
        cb_audio.pack(side="left", padx=(0, 8))

        cb_top = tk.Checkbutton(
            sw_row1, 
            text="Always on Top", 
            variable=self.var_always_on_top, 
            font=("Segoe UI", 8), 
            fg=TXT_DARK, 
            bg=BG_CARD, 
            activebackground=BG_CARD, 
            selectcolor=BG_CARD
        )
        cb_top.pack(side="left")

        sw_row2 = tk.Frame(card, bg=BG_CARD)
        sw_row2.pack(fill="x", pady=(2, 0))

        cb_off = tk.Checkbutton(
            sw_row2, 
            text=self.tr("off_cb"), 
            variable=self.var_turn_screen_off, 
            font=("Segoe UI", 8), 
            fg=TXT_DARK, 
            bg=BG_CARD, 
            activebackground=BG_CARD, 
            selectcolor=BG_CARD
        )
        cb_off.pack(side="left", padx=(0, 10))
        cb_dex = tk.Checkbutton(sw_row2, text=self.tr("dex_cb"), variable=self.var_dex_mode, font=("Segoe UI", 8, "bold"), fg=TXT_DARK, bg=BG_CARD, activebackground=BG_CARD, selectcolor=BG_CARD)
        cb_dex.pack(side="left", padx=(0, 10))

        cb_full = tk.Checkbutton(
            sw_row2, 
            text=self.tr("full_cb"), 
            variable=self.var_fullscreen, 
            font=("Segoe UI", 8, "bold"), 
            fg=TXT_DARK, 
            bg=BG_CARD, 
            activebackground=BG_CARD, 
            selectcolor=BG_CARD
        )
        cb_full.pack(side="left")

        cb_stretched = tk.Checkbutton(
            sw_row2, 
            text="Layar Penuh Rapat (Stretched / Tanpa Sisa Hitam)", 
            variable=self.var_stretched, 
            font=("Segoe UI", 8, "bold"), 
            fg=TXT_DARK, 
            bg=BG_CARD, 
            activebackground=BG_CARD, 
            selectcolor=BG_CARD
        )
        cb_stretched.pack(side="left", padx=(10, 0))

    def _build_card_quick_tools(self, parent=None):
        card = tk.Frame(parent or self, bg=BG_CARD, highlightbackground=BD_CARD, highlightthickness=1, padx=14, pady=8)
        card.pack(fill="x")

        tk.Label(card, text="KONTROL CEPAT & NAVIGASI REMOTE HP", font=("Segoe UI", 8, "bold"), fg=TXT_MUTED, bg=BG_CARD).pack(anchor="w", pady=(0, 4))

        row = tk.Frame(card, bg=BG_CARD)
        row.pack(fill="x")

        FlatOutlineButton(row, text="Back", font=("Segoe UI", 8, "bold"), pady=4, command=lambda: self.send_nav_key(4)).pack(side="left", fill="x", expand=True, padx=(0, 2))
        FlatOutlineButton(row, text="Home", font=("Segoe UI", 8, "bold"), pady=4, command=lambda: self.send_nav_key(3)).pack(side="left", fill="x", expand=True, padx=2)
        FlatOutlineButton(row, text="Apps", font=("Segoe UI", 8, "bold"), pady=4, command=lambda: self.send_nav_key(187)).pack(side="left", fill="x", expand=True, padx=2)
        FlatOutlineButton(row, text="Shot", font=("Segoe UI", 8, "bold"), pady=4, command=self.take_screenshot).pack(side="left", fill="x", expand=True, padx=2)
        FlatOutlineButton(row, text="Power", font=("Segoe UI", 8, "bold"), pady=4, command=self.wake_phone).pack(side="left", fill="x", expand=True, padx=(2, 0))

        # Row Pengatur Rasio Layar 16:9
        row_ratio = tk.Frame(card, bg=BG_CARD)
        row_ratio.pack(fill="x", pady=(6, 2))

        FlatOutlineButton(
            row_ratio, 
            text=self.tr("ratio_fit"), 
            font=("Segoe UI", 8, "bold"), 
            pady=4, 
            command=self.set_ratio_16_9
        ).pack(side="left", fill="x", expand=True, padx=(0, 2))

        FlatOutlineButton(
            row_ratio, 
            text=self.tr("ratio_reset"), 
            font=("Segoe UI", 8), 
            pady=4, 
            command=self.reset_ratio
        ).pack(side="right", fill="x", expand=True, padx=(2, 0))

        # Row Pilihan Profil Game Bebas Bentrok
        row_prof = tk.Frame(card, bg=BG_CARD)
        row_prof.pack(fill="x", pady=(6, 2))

        tk.Label(row_prof, text="Pilih Game:", font=("Segoe UI", 8, "bold"), fg=TXT_BLACK, bg=BG_CARD).pack(side="left", padx=(0, 4))

        if not hasattr(self, "game_profile_var"):
            self.game_profile_var = tk.StringVar(value="asphalt")

        def _set_prof(mode):
            self.game_profile_var.set(mode)
            t = self.theme
            if mode == "asphalt":
                self.btn_prof_asphalt.config(bg="#064E3B", fg="#34D399")
                self.btn_prof_roblox.config(bg=t["BTN_OUTLINE_BG"], fg=t["BTN_OUTLINE_FG"])
                self.guide_box.config(bg="#064E3B")
                self.lbl_game_desc.config(text=self.tr("race_desc"), fg="#F8FAFC", bg="#064E3B")
                self.log("Mode game dialihkan ke ASPHALT LEGENDS (A=Drift, D=Nitro).")
            else:
                self.btn_prof_asphalt.config(bg=t["BTN_OUTLINE_BG"], fg=t["BTN_OUTLINE_FG"])
                self.btn_prof_roblox.config(bg="#0F172A", fg="#38BDF8")
                self.guide_box.config(bg="#0F172A")
                self.lbl_game_desc.config(text=self.tr("wasd_desc"), fg="#38BDF8", bg="#0F172A")
                self.log("Mode game dialihkan ke ROBLOX / NATIVE KEYBOARD.")

        self.btn_prof_asphalt = FlatOutlineButton(
            row_prof,
            text=self.tr("prof_race"),
            font=("Segoe UI", 8, "bold"),
            bg="#064E3B",
            fg="#34D399",
            padx=6,
            pady=3,
            command=lambda: _set_prof("asphalt")
        )
        self.btn_prof_asphalt.pack(side="left", fill="x", expand=True, padx=(0, 2))

        self.btn_prof_roblox = FlatOutlineButton(
            row_prof,
            text=self.tr("prof_wasd"),
            font=("Segoe UI", 8, "bold"),
            padx=6,
            pady=3,
            command=lambda: _set_prof("roblox")
        )
        self.btn_prof_roblox.pack(side="left", fill="x", expand=True, padx=(2, 0))

        # Banner Panduan Status Game Aktif
        self.guide_box = tk.Frame(card, bg="#064E3B", relief="solid", bd=1, padx=6, pady=3)
        self.guide_box.pack(fill="x", pady=(4, 0))

        self.lbl_game_desc = tk.Label(
            self.guide_box,
            text=self.tr("race_desc"),
            font=("Segoe UI", 7, "bold"),
            fg="#F8FAFC",
            bg="#064E3B"
        )
        self.lbl_game_desc.pack(anchor="w")

    def get_selected_device_id(self):
        val = self.device_combo.get().strip()
        if "(" in val and ")" in val:
            return val.split("(")[-1].rstrip(")")
        if self.connected_devices:
            return self.connected_devices[0]["id"]
        return None

    def send_nav_key(self, keycode):
        dev_id = self.get_selected_device_id()
        if not dev_id:
            return
        threading.Thread(target=lambda: self._run_cmd([ADB_BIN, "-s", dev_id, "shell", "input", "keyevent", str(keycode)]), daemon=True).start()

    def take_screenshot(self):
        dev_id = self.get_selected_device_id()
        if not dev_id:
            return
        def _shot():
            t = int(time.time())
            save_path = os.path.join(os.path.expanduser("~"), "Pictures", f"RapScrcpy_Screenshot_{t}.png")
            os.makedirs(os.path.dirname(save_path), exist_ok=True)
            self._run_cmd([ADB_BIN, "-s", dev_id, "shell", "screencap", "-p", "/sdcard/scrcpy_temp.png"])
            self._run_cmd([ADB_BIN, "-s", dev_id, "pull", "/sdcard/scrcpy_temp.png", save_path])
            self._run_cmd([ADB_BIN, "-s", dev_id, "shell", "rm", "/sdcard/scrcpy_temp.png"])
            self.log(f"Screenshot tersimpan di Gambar: {os.path.basename(save_path)}")
        threading.Thread(target=_shot, daemon=True).start()

    def wake_phone(self):
        self.send_nav_key(26)

    def set_ratio_16_9(self):
        dev_id = self.get_selected_device_id()
        if not dev_id or dev_id in ("-", "[SEMUA HP TERHUBUNG]"):
            self.log("Pilih perangkat HP terlebih dahulu.")
            return
        def _set():
            out = self._run_cmd([ADB_BIN, "-s", dev_id, "shell", "wm", "size"])
            m = re.search(r'Physical size:\s*(\d+)x(\d+)', out)
            if not m:
                m = re.search(r'(\d+)x(\d+)', out)
            if m:
                w, h = int(m.group(1)), int(m.group(2))
                new_h = int(w * 16 / 9)
                if new_h % 2 != 0:
                    new_h += 1
                self._run_cmd([ADB_BIN, "-s", dev_id, "shell", "wm", "size", f"{w}x{new_h}"])
                self.after(0, lambda: self.log(f"Rasio HP [{dev_id}] diset ke 16:9 ({w}x{new_h})! Sisa hitam atas-bawah hilang."))
            else:
                self._run_cmd([ADB_BIN, "-s", dev_id, "shell", "wm", "size", "1080x1920"])
                self.after(0, lambda: self.log(f"Rasio HP [{dev_id}] diset ke 16:9 (1080x1920)!"))
        threading.Thread(target=_set, daemon=True).start()

    def reset_ratio(self):
        dev_id = self.get_selected_device_id()
        if not dev_id or dev_id in ("-", "[SEMUA HP TERHUBUNG]"):
            self.log("Pilih perangkat HP terlebih dahulu.")
            return
        def _res():
            self._run_cmd([ADB_BIN, "-s", dev_id, "shell", "wm", "size", "reset"])
            self.after(0, lambda: self.log(f"Rasio HP [{dev_id}] dikembalikan ke resolusi fisik default."))
        threading.Thread(target=_res, daemon=True).start()

    def _game_keymapper_loop(self):
        import ctypes
        from ctypes import wintypes
        u32 = ctypes.windll.user32

        WM_MOUSEMOVE = 0x0200
        WM_LBUTTONDOWN = 0x0201
        WM_LBUTTONUP = 0x0202
        MK_LBUTTON = 0x0001

        VK_A = 0x41
        VK_D = 0x44
        VK_W = 0x57
        VK_S = 0x53
        VK_SPACE = 0x20
        VK_SHIFT = 0x10
        VK_LEFT = 0x25
        VK_UP = 0x26
        VK_RIGHT = 0x27
        VK_DOWN = 0x28

        active_hold = None
        prev_drift = False
        prev_nitro = False

        while self.is_monitoring:
            try:
                if not self.winfo_exists():
                    break
                if not self.var_game_mode.get():
                    if active_hold is not None:
                        active_hold = None
                    time.sleep(0.1)
                    continue
            except Exception:
                break

            fg_hwnd = u32.GetForegroundWindow()
            if not fg_hwnd:
                time.sleep(0.04)
                continue

            cls_buf = ctypes.create_unicode_buffer(128)
            u32.GetClassNameW(fg_hwnd, cls_buf, 128)
            if cls_buf.value != "SDL_app":
                if active_hold is not None:
                    post_point(x_drift, y_drift, down=False)
                    post_point(x_nitro, y_nitro, down=False)
                    active_hold = None
                time.sleep(0.04)
                continue

            rect = wintypes.RECT()
            u32.GetClientRect(fg_hwnd, ctypes.byref(rect))
            w = rect.right - rect.left
            h = rect.bottom - rect.top
            if w < 100 or h < 100:
                time.sleep(0.04)
                continue

            profile = self.game_profile_var.get() if hasattr(self, "game_profile_var") else "asphalt"
            if profile != "asphalt":
                if active_hold is not None:
                    post_point(x_drift, y_drift, down=False)
                    post_point(x_nitro, y_nitro, down=False)
                    active_hold = None
                time.sleep(0.04)
                continue

            # Koordinat Presisi Asphalt Legends (Anti-Nyasar & 100% Bebas ESC)
            x_drift = int(w * 0.14)
            y_drift = int(h * 0.82)
            x_nitro = int(w * 0.86)
            y_nitro = int(h * 0.82)
            x_left = int(w * 0.22)
            y_left = int(h * 0.60)
            x_right = int(w * 0.78)
            y_right = int(h * 0.60)

            def post_point(x, y, down=True):
                lp = (y << 16) | (x & 0xFFFF)
                u32.PostMessageW(fg_hwnd, WM_MOUSEMOVE, MK_LBUTTON if down else 0, lp)
                msg = WM_LBUTTONDOWN if down else WM_LBUTTONUP
                u32.PostMessageW(fg_hwnd, msg, MK_LBUTTON if down else 0, lp)

            # Tombol:
            # [A] = DRIFT (Tahan untuk terus ngedrift)
            # [D] = NITRO BOOST (Tap / Spam untuk Nitro & Shockwave)
            # [◀/▶] = Kemudi Panah
            key_drift = bool(
                (u32.GetAsyncKeyState(VK_A) & 0x8000) or
                (u32.GetAsyncKeyState(VK_SPACE) & 0x8000) or
                (u32.GetAsyncKeyState(VK_S) & 0x8000) or
                (u32.GetAsyncKeyState(VK_DOWN) & 0x8000)
            )
            key_nitro = bool(
                (u32.GetAsyncKeyState(VK_D) & 0x8000) or
                (u32.GetAsyncKeyState(VK_SHIFT) & 0x8000) or
                (u32.GetAsyncKeyState(VK_W) & 0x8000) or
                (u32.GetAsyncKeyState(VK_UP) & 0x8000)
            )
            key_left = bool(u32.GetAsyncKeyState(VK_LEFT) & 0x8000)
            key_right = bool(u32.GetAsyncKeyState(VK_RIGHT) & 0x8000)

            # COMBO NITRO-DRIFT: Jika sedang menahan Drift [A], lalu pencet Nitro [D]
            # Kita lakukan micro-pulse Nitro (35ms) langsung di window Scrcpy, lalu drift langsung dipulihkan!
            # 100% Presisi, ZERO-LAG, dan TIDAK AKAN PERNAH KENA TOMBOL ESC/PAUSE!
            if key_drift and (key_nitro and not prev_nitro):
                post_point(x_drift, y_drift, down=False)
                post_point(x_nitro, y_nitro, down=True)
                time.sleep(0.035)
                post_point(x_nitro, y_nitro, down=False)
                post_point(x_drift, y_drift, down=True)
                prev_nitro = key_nitro
                prev_drift = key_drift
                active_hold = 'drift'
                time.sleep(0.01)
                continue

            prev_drift = key_drift
            prev_nitro = key_nitro

            # Tentukan target tahan (Hold):
            if key_drift:
                target_hold = 'drift'
            elif key_nitro:
                target_hold = 'nitro'
            elif key_left:
                target_hold = 'left'
            elif key_right:
                target_hold = 'right'
            else:
                target_hold = None

            if target_hold != active_hold:
                if active_hold == 'drift':
                    post_point(x_drift, y_drift, down=False)
                elif active_hold == 'nitro':
                    post_point(x_nitro, y_nitro, down=False)
                elif active_hold == 'left':
                    post_point(x_left, y_left, down=False)
                elif active_hold == 'right':
                    post_point(x_right, y_right, down=False)

                if target_hold == 'drift':
                    post_point(x_drift, y_drift, down=True)
                elif target_hold == 'nitro':
                    post_point(x_nitro, y_nitro, down=True)
                elif target_hold == 'left':
                    post_point(x_left, y_left, down=True)
                elif target_hold == 'right':
                    post_point(x_right, y_right, down=True)

                active_hold = target_hold
            else:
                # KEEP-ALIVE AKTIF DENGAN MICRO-JITTER:
                # Beri micro-jitter 1 pixel agar SDL & driver layar HP TIDAK PERNAH mengira idle/timeout!
                # Ini menjamin Drift & Nitro TIDAK AKAN PERNAH KELEPAS SENDIRI!
                jitter = int(time.time() * 100) % 2
                if active_hold == 'drift':
                    lp = (y_drift << 16) | ((x_drift + jitter) & 0xFFFF)
                    u32.PostMessageW(fg_hwnd, WM_MOUSEMOVE, MK_LBUTTON, lp)
                elif active_hold == 'nitro':
                    lp = (y_nitro << 16) | ((x_nitro + jitter) & 0xFFFF)
                    u32.PostMessageW(fg_hwnd, WM_MOUSEMOVE, MK_LBUTTON, lp)
                elif active_hold == 'left':
                    lp = (y_left << 16) | ((x_left + jitter) & 0xFFFF)
                    u32.PostMessageW(fg_hwnd, WM_MOUSEMOVE, MK_LBUTTON, lp)
                elif active_hold == 'right':
                    lp = (y_right << 16) | ((x_right + jitter) & 0xFFFF)
                    u32.PostMessageW(fg_hwnd, WM_MOUSEMOVE, MK_LBUTTON, lp)

            time.sleep(0.015)

    def _build_footer(self):
        footer = tk.Frame(self, bg=BG_APP)
        footer.pack(fill="x", padx=22, pady=(4, 8))

        self.lbl_footer_status = tk.Label(footer, text=self.tr("ready"), font=("Segoe UI", 8), fg=TXT_DARK, bg=BG_APP)
        self.lbl_footer_status.pack(side="left")

        btn_restart = FlatOutlineButton(
            footer,
            text="Restart ADB",
            font=("Segoe UI", 8),
            padx=10,
            pady=2,
            command=self.restart_adb
        )
        btn_restart.pack(side="right")

        self.btn_update = FlatOutlineButton(
            footer,
            text=self.tr("check_update"),
            font=("Segoe UI", 8),
            padx=10,
            pady=2,
            command=self.check_for_updates
        )
        self.btn_update.pack(side="right", padx=(0, 6))

        lbl_gh = tk.Label(
            footer,
            text=f"v{APP_VERSION} · github.com/{GITHUB_OWNER}",
            font=("Segoe UI", 8, "underline"),
            fg=TXT_MUTED,
            bg=BG_APP,
            cursor="hand2"
        )
        lbl_gh.bind("<Button-1>", lambda e: webbrowser.open(GITHUB_URL))
        lbl_gh.pack(side="right", padx=(0, 10))

    def log(self, text):
        if hasattr(self, "lbl_footer_status") and self.lbl_footer_status.winfo_exists():
            self.lbl_footer_status.config(text=text)

    @staticmethod
    def _parse_ver(v):
        import re as _re
        nums = [int(x) for x in _re.findall(r"\d+", str(v or ""))]
        return tuple((nums + [0, 0, 0])[:3])

    def check_for_updates(self):
        self.log(self.tr("checking_update"))
        if hasattr(self, "btn_update") and self.btn_update.winfo_exists():
            self.btn_update.config(state="disabled")

        def worker():
            try:
                req = urllib.request.Request(
                    GITHUB_RELEASES_API,
                    headers={"User-Agent": f"RapScrcpy/{APP_VERSION}", "Accept": "application/vnd.github+json"},
                )
                with urllib.request.urlopen(req, timeout=8) as resp:
                    data = json.loads(resp.read().decode("utf-8", errors="replace"))
                tag = str(data.get("tag_name") or "").strip()
                html_url = str(data.get("html_url") or GITHUB_URL)
                body = str(data.get("body") or "").strip()
                has_new = bool(tag) and self._parse_ver(tag) > self._parse_ver(APP_VERSION)
                self.after(0, lambda: self._show_update_dialog(True, has_new, tag or f"v{APP_VERSION}", html_url, body, ""))
            except Exception as exc:
                self.after(0, lambda: self._show_update_dialog(False, False, f"v{APP_VERSION}", GITHUB_URL, "", str(exc)))

        threading.Thread(target=worker, daemon=True).start()

    def _show_update_dialog(self, ok, has_new, latest_tag, url, notes, err):
        if hasattr(self, "btn_update") and self.btn_update.winfo_exists():
            self.btn_update.config(state="normal")
        self.log(self.tr("ready"))

        t = THEMES.get(load_saved_theme(), THEMES["dark"])
        win = tk.Toplevel(self)
        win.title(self.tr("update_avail_title") if has_new else (self.tr("update_latest_title") if ok else self.tr("update_err_title")))
        win.geometry("420x250")
        win.resizable(False, False)
        win.configure(bg=t["BG_APP"])
        win.transient(self)
        win.grab_set()

        card = tk.Frame(win, bg=t["BG_CARD"], highlightbackground=t["BD_CARD"], highlightthickness=1, padx=18, pady=16)
        card.pack(fill="both", expand=True, padx=14, pady=14)

        if has_new:
            hdr = f"RapScrcpy {latest_tag} is available (current: v{APP_VERSION})" if self.lang == "en" else f"RapScrcpy {latest_tag} tersedia (terpasang: v{APP_VERSION})"
            detail = (notes[:260] + "...") if len(notes) > 260 else (notes or GITHUB_REPO)
        elif ok:
            hdr = f"RapScrcpy v{APP_VERSION} is up to date." if self.lang == "en" else f"RapScrcpy v{APP_VERSION} sudah versi terbaru."
            detail = self.tr("star_note")
        else:
            hdr = "Could not reach GitHub Releases API." if self.lang == "en" else "Tidak dapat terhubung ke GitHub Releases."
            detail = f"{err}\n\n{GITHUB_URL}" if err else GITHUB_URL

        tk.Label(card, text=hdr, font=("Segoe UI", 10, "bold"), fg=t["TXT_BLACK"], bg=t["BG_CARD"], wraplength=355, justify="left").pack(anchor="w", pady=(0, 8))
        tk.Label(card, text=detail, font=("Segoe UI", 9), fg=t["TXT_MUTED"], bg=t["BG_CARD"], wraplength=355, justify="left").pack(anchor="w", pady=(0, 12))
        tk.Label(card, text=f"Repository: {GITHUB_URL}", font=("Consolas", 8), fg=t["TITLE_SCRCPY"], bg=t["BG_CARD"]).pack(anchor="w", pady=(0, 12))

        btns = tk.Frame(card, bg=t["BG_CARD"])
        btns.pack(fill="x", side="bottom")
        SolidHeroButton(btns, text=self.tr("open_github"), font=("Segoe UI", 8, "bold"), padx=12, pady=5, command=lambda: webbrowser.open(url)).pack(side="left", padx=(0, 6))
        FlatOutlineButton(btns, text=self.tr("visit_profile"), font=("Segoe UI", 8), padx=10, pady=5, command=lambda: webbrowser.open(GITHUB_PROFILE_URL)).pack(side="left")
        FlatOutlineButton(btns, text="Close" if self.lang == "en" else "Tutup", font=("Segoe UI", 8), padx=10, pady=5, command=win.destroy).pack(side="right")

    def _run_cmd(self, cmd_list, timeout=8):
        try:
            res = subprocess.run(cmd_list, capture_output=True, text=True, timeout=timeout, creationflags=subprocess.CREATE_NO_WINDOW)
            return res.stdout.strip()
        except subprocess.TimeoutExpired:
            return "TIMEOUT"
        except Exception as e:
            return str(e)

    def get_scrcpy_metrics(self):
        if not hasattr(self, "_scrcpy_proc"):
            self._scrcpy_proc = None

        if self._scrcpy_proc is not None:
            try:
                if self._scrcpy_proc.is_running() and self._scrcpy_proc.name().lower() == "scrcpy.exe":
                    rss_mb = round(self._scrcpy_proc.memory_info().rss / (1024 * 1024), 1)
                    cpu_pct = round(self._scrcpy_proc.cpu_percent(interval=None), 1)
                    return {"running": True, "ram": f"RAM {rss_mb} MB", "cpu": f"CPU {cpu_pct}%"}
            except Exception:
                self._scrcpy_proc = None

        for p in psutil.process_iter(['name']):
            try:
                if p.name().lower() == "scrcpy.exe":
                    self._scrcpy_proc = p
                    self._scrcpy_proc.cpu_percent(interval=None)
                    rss_mb = round(self._scrcpy_proc.memory_info().rss / (1024 * 1024), 1)
                    return {"running": True, "ram": f"RAM {rss_mb} MB", "cpu": "CPU < 1%"}
            except Exception:
                pass

        self._scrcpy_proc = None
        return {"running": False, "ram": "RAM 0 MB", "cpu": "CPU 0%"}

    def is_scrcpy_running(self):
        if hasattr(self, "_scrcpy_proc") and self._scrcpy_proc is not None:
            try:
                if self._scrcpy_proc.is_running() and self._scrcpy_proc.name().lower() == "scrcpy.exe":
                    return True
            except Exception:
                self._scrcpy_proc = None
        for p in psutil.process_iter(['name']):
            try:
                if p.info['name'] and p.info['name'].lower() == "scrcpy.exe":
                    self._scrcpy_proc = p
                    return True
            except Exception:
                pass
        return False

    def check_device_status(self):
        output = self._run_cmd([ADB_BIN, "devices", "-l"])
        lines = [l.strip() for l in output.splitlines() if l.strip() and not l.startswith("*")]

        connected = []
        unauth = []
        seen_ips = set()

        sorted_lines = sorted(lines[1:], key=lambda x: 0 if ":5555" in x else 1)

        for line in sorted_lines:
            parts = line.split()
            if len(parts) >= 2:
                dev_id = parts[0]
                status = parts[1]
                model = "Android Device"
                for p in parts[2:]:
                    if p.startswith("model:"):
                        model = p.replace("model:", "").replace("_", " ")

                if "._adb" in dev_id:
                    continue

                ip_base = dev_id.split(":")[0] if ":" in dev_id else dev_id
                if ip_base in seen_ips and ":" in dev_id and not dev_id.endswith(":5555"):
                    continue
                seen_ips.add(ip_base)

                if status == "device":
                    is_wifi = ":" in dev_id
                    connected.append({"id": dev_id, "model": model, "is_wifi": is_wifi})
                elif status == "unauthorized":
                    unauth.append({"id": dev_id, "model": model})
                elif status == "offline":
                    threading.Thread(target=lambda d=dev_id: self._run_cmd([ADB_BIN, "disconnect", d]), daemon=True).start()

        is_running = self.is_scrcpy_running()
        if is_running:
            self.lbl_mirror_pill.config(text="Sesi Aktif", fg="#34D399", bg="#064E3B")
            metrics = self.get_scrcpy_metrics()
            self.lbl_ram.config(text=metrics["ram"])
            self.lbl_cpu.config(text=metrics["cpu"])
        else:
            self.lbl_mirror_pill.config(text="Siaga", fg=TXT_MUTED, bg="#1E293B")
            self.lbl_ram.config(text="RAM 0 MB")
            self.lbl_cpu.config(text="CPU 0%")

        if self.prev_device_count == 0 and len(connected) == 1 and self.var_auto_open.get():
            if not is_running:
                self.after(200, self.launch_scrcpy)

        self.prev_device_count = len(connected)
        self.connected_devices = connected
        self.unauth_devices = unauth

        if not connected:
            self.locked_device_id = None
            self.locked_device_model = None
            if unauth:
                items = [f"{u['model']} ({u['id']}) - Butuh Izin" for u in unauth]
                self.device_combo.config(values=items)
                self.device_combo.current(0)
                self.lbl_dev_badge.config(text=self.tr("unauth_badge"), fg="#FBBF24")
                self.lbl_dev_sub.config(text="👉 Buka layar HP Android Anda & tekan 'Izinkan'!")
                self.lbl_dev_id.config(text=unauth[0]["id"])
            else:
                self.device_combo.config(values=["Tidak ada HP terdeteksi"])
                self.device_combo.current(0)
                self.lbl_dev_badge.config(text="DISCONNECTED", fg="#F87171")
                self.lbl_dev_sub.config(text="")
                self.lbl_dev_id.config(text="-")
        elif len(connected) == 1:
            d = connected[0]
            self.locked_device_id = d["id"]
            self.locked_device_model = d["model"]
            item = f"{d['model']} ({d['id']})"
            self.device_combo.config(values=[item])
            self.device_combo.set(item)
            conn_type = "Wireless Wi-Fi" if d["is_wifi"] else "Kabel USB Native"
            self.lbl_dev_badge.config(text=f"CONNECTED ({conn_type.upper()})", fg="#34D399")
            self.lbl_dev_sub.config(text="")
            self.lbl_dev_id.config(text=d["id"])
        else:
            all_item = self.tr("open_all", n=len(connected))
            items = [all_item] + [f"{c['model']} ({c['id']})" for c in connected]
            self.device_combo.config(values=items)

            matched_item = None
            if self.locked_device_id == "ALL":
                matched_item = all_item
            else:
                for c in connected:
                    if self.locked_device_id and c["id"] == self.locked_device_id:
                        matched_item = f"{c['model']} ({c['id']})"
                        break
                if not matched_item and self.locked_device_model:
                    for c in connected:
                        if c["model"] == self.locked_device_model:
                            matched_item = f"{c['model']} ({c['id']})"
                            self.locked_device_id = c["id"]
                            break

            if matched_item and matched_item in items:
                self.device_combo.set(matched_item)
                if matched_item == all_item:
                    self.lbl_dev_id.config(text="[SEMUA HP TERHUBUNG]")
                    self.lbl_dev_badge.config(text=f"CONNECTED ({len(connected)} HP AKTIF)", fg="#34D399")
                else:
                    dev_id = matched_item.split("(")[-1].rstrip(")")
                    self.lbl_dev_id.config(text=dev_id)
                    for c in connected:
                        if c["id"] == dev_id:
                            ct = "WIRELESS WI-FI" if c["is_wifi"] else "KABEL USB NATIVE"
                            self.lbl_dev_badge.config(text=f"CONNECTED ({ct})", fg="#34D399")
                            break
            else:
                chosen = items[1]
                self.device_combo.set(chosen)
                self.locked_device_id = connected[0]["id"]
                self.locked_device_model = connected[0]["model"]
                self.lbl_dev_id.config(text=connected[0]["id"])
                ct = "WIRELESS WI-FI" if connected[0]["is_wifi"] else "KABEL USB NATIVE"
                self.lbl_dev_badge.config(text=f"CONNECTED ({ct})", fg="#34D399")

            self.lbl_dev_sub.config(text="")

    def _on_device_selected(self, event=None):
        sel = self.device_combo.get().strip()
        if "BUKA SEMUA" in sel:
            self.locked_device_id = "ALL"
            self.locked_device_model = "ALL"
            self.lbl_dev_id.config(text="[SEMUA HP TERHUBUNG]")
            self.lbl_dev_badge.config(text=f"CONNECTED ({len(self.connected_devices)} HP TERHUBUNG)", fg="#34D399")
        elif "(" in sel and ")" in sel:
            dev_id = sel.split("(")[-1].rstrip(")")
            self.locked_device_id = dev_id
            for d in self.connected_devices:
                if d["id"] == dev_id:
                    self.locked_device_model = d["model"]
                    ct = "WIRELESS WI-FI" if d["is_wifi"] else "KABEL USB NATIVE"
                    self.lbl_dev_badge.config(text=f"CONNECTED ({ct})", fg="#34D399")
                    break
            self.lbl_dev_id.config(text=dev_id)

    def copy_device_id(self):
        text = self.lbl_dev_id.cget("text")
        if text and text not in ("-", "[SEMUA HP TERHUBUNG]"):
            self.clipboard_clear()
            self.clipboard_append(text)
            self.log(f"ID Perangkat {text} disalin!")
        elif self.connected_devices:
            ids = ", ".join([d["id"] for d in self.connected_devices])
            self.clipboard_clear()
            self.clipboard_append(ids)
            self.log("Semua ID perangkat disalin!")
        else:
            self.log("Tidak ada ID perangkat untuk disalin.")

    def disconnect_device(self):
        sel = self.device_combo.get().strip()
        sel_id = self.get_selected_device_id()

        if not self.connected_devices and not self.unauth_devices:
            self.log("Tidak ada perangkat yang sedang terhubung.")
            return

        if "BUKA SEMUA" in sel or not sel_id or sel_id == "[SEMUA HP TERHUBUNG]":
            confirm = messagebox.askyesno(
                "Putuskan Semua Sambungan",
                "Apakah Anda yakin ingin memutuskan sambungan SEMUA HP nirkabel (Wi-Fi)?"
            )
            if not confirm:
                return

            self.log("Memutuskan semua perangkat Wi-Fi...")
            def _disc_all():
                self._run_cmd(["taskkill", "/F", "/IM", "scrcpy.exe"])
                self._run_cmd([ADB_BIN, "disconnect"])
                self.after(0, self.check_device_status)
                self.after(0, lambda: self.log("Semua sambungan HP Wi-Fi telah dilepas."))
            threading.Thread(target=_disc_all, daemon=True).start()

        else:
            if ":" not in sel_id:
                messagebox.showinfo(
                    "Perangkat Kabel USB",
                    f"Perangkat ({sel_id}) terhubung via kabel USB fisik.\n\n"
                    "Untuk melepas perangkat kabel USB, silakan cabut kabelnya langsung dari laptop."
                )
                return

            model_name = sel_id
            for d in self.connected_devices:
                if d["id"] == sel_id:
                    model_name = d["model"]
                    break

            confirm = messagebox.askyesno(
                f"Putuskan {model_name}",
                f"Apakah Anda yakin ingin melepas sambungan HP:\n{model_name} ({sel_id})?"
            )
            if not confirm:
                return

            self.log(f"Memutuskan sambungan {model_name} [{sel_id}]...")
            def _disc_single():
                cmd = f'Get-CimInstance Win32_Process -Filter "Name = \'scrcpy.exe\'" | Where-Object {{ $_.CommandLine -like "* -s {sel_id} *" -or $_.CommandLine -like "* -s {sel_id}" }} | ForEach-Object {{ Stop-Process -Id $_.ProcessId -Force }}'
                subprocess.run(["powershell", "-NoProfile", "-Command", cmd], capture_output=True, creationflags=subprocess.CREATE_NO_WINDOW)
                
                self._run_cmd([ADB_BIN, "disconnect", sel_id])
                self.after(0, self.check_device_status)
                self.after(0, lambda: self.log(f"Sambungan {model_name} [{sel_id}] berhasil dilepas."))
            threading.Thread(target=_disc_single, daemon=True).start()

    def launch_scrcpy(self):
        if not self.connected_devices:
            self.check_device_status()
            if self.unauth_devices:
                u = self.unauth_devices[0]
                messagebox.showwarning(
                    "Butuh Izin di HP", 
                    f"HP ({u['id']}) terdeteksi tetapi belum diizinkan.\n\n"
                    "Silakan buka layar HP Anda sekarang, lalu centang 'Selalu izinkan dari komputer ini' dan tekan 'Izinkan'!"
                )
                return
            if not self.connected_devices:
                messagebox.showwarning(
                    "Perangkat Belum Siap", 
                    "Tidak ada HP Android yang terdeteksi via ADB!\nSilakan klik 'PINDAI & SAMBUNGKAN SEMUA HP (WI-FI)' atau colok kabel USB."
                )
                return

        sel = self.device_combo.get().strip()
        if "BUKA SEMUA" in sel:
            self.log(f"Membuka {len(self.connected_devices)} layar HP sekaligus...")
            for d in self.connected_devices:
                self._launch_single_device(d["id"], d["model"], is_multi=True)
        else:
            target_id = self.get_selected_device_id()
            target_model = "Android Device"
            for d in self.connected_devices:
                if d["id"] == target_id:
                    target_model = d["model"]
                    break
            if target_id:
                self._launch_single_device(target_id, target_model, is_multi=False)

    def _launch_single_device(self, dev_id, model, is_multi=False):
        args = [SCRCPY_BIN, "-s", dev_id, f"--window-title=RapScrcpy - {model} ({dev_id})"]

        # ZERO-BUFFER ULTRA LOW LATENCY PRESETS:
        preset = self.preset_var.get()
        if preset == "ultra":
            args += ["-m", "1024", "-b", "3M"]
        elif preset == "720":
            args += ["-m", "1280", "-b", "4M"]
        elif preset == "1080":
            args += ["-m", "1600", "-b", "6M"]
        else:
            args += ["-m", "1024", "-b", "3M"]

        # Hardware H264 + Direct3D 11 VA + Tanpa Buffer = Realtime Responsif!
        args += [
            "--max-fps=60", 
            "--hwdec=auto", 
            "--video-codec=h264",
            "--no-mouse-hover"
        ]

        if not self.var_audio.get():
            args.append("--no-audio")

        if self.var_fullscreen.get() and not is_multi:
            args.append("--fullscreen")

        if self.var_stretched.get():
            args.append("--render-fit=stretched")

        if self.var_always_on_top.get() and (not self.var_fullscreen.get() or is_multi):
            args.append("--always-on-top")

        if self.var_turn_screen_off.get():
            args.append("--turn-screen-off")

        if self.var_dex_mode.get():
            is_wifi = ":" in str(dev_id)
            args = [
                SCRCPY_BIN, "-s", dev_id, f"--window-title=RapScrcpy DeX - {model} ({dev_id})",
                "--disable-screensaver", "--stay-awake", "--video-codec=h264",
                f"--video-bit-rate={'8M' if is_wifi else '16M'}",
                f"--audio-bit-rate={'128k' if is_wifi else '256k'}",
                f"--max-fps={'60' if is_wifi else '144'}",
                "--new-display=1920x1080/240", "--orientation=0", "-K", "-M", "-G",
            ]
            if self.var_fullscreen.get() and not is_multi:
                args.append("--fullscreen")
            if not self.var_audio.get():
                args.append("--no-audio")
        elif self.var_game_mode.get():
            prof = self.game_profile_var.get() if hasattr(self, "game_profile_var") else "asphalt"
            if prof == "asphalt":
                args.append("--keyboard=disabled")
                args.append("--gamepad=disabled")
            else:
                args.append("--keyboard=uhid")
                args.append("--gamepad=uhid")

        self.log(f"Membuka layar {model} [{dev_id}]...")
        try:
            subprocess.Popen(args, creationflags=subprocess.CREATE_NO_WINDOW)
            self.log(f"Layar {model} berhasil dibuka (Zero-Lag Mode)!")
            self.lbl_mirror_pill.config(text="Sesi Aktif", fg="#34D399", bg="#064E3B")
        except Exception as e:
            messagebox.showerror("Error", f"Gagal menjalankan Scrcpy untuk {model}:\n{e}")

    def stop_scrcpy(self):
        sel_id = self.get_selected_device_id()
        sel = self.device_combo.get().strip()
        if "BUKA SEMUA" in sel or not sel_id:
            self._run_cmd(["taskkill", "/F", "/IM", "scrcpy.exe"])
            self.log("Semua sesi Scrcpy ditutup.")
        else:
            cmd = f'Get-CimInstance Win32_Process -Filter "Name = \'scrcpy.exe\'" | Where-Object {{ $_.CommandLine -like "* -s {sel_id} *" -or $_.CommandLine -like "* -s {sel_id}" }} | ForEach-Object {{ Stop-Process -Id $_.ProcessId -Force }}'
            subprocess.run(["powershell", "-NoProfile", "-Command", cmd], capture_output=True, creationflags=subprocess.CREATE_NO_WINDOW)
            self.log(f"Sesi Scrcpy [{sel_id}] ditutup.")
        
        is_running = self.is_scrcpy_running()
        if not is_running:
            self.lbl_mirror_pill.config(text="Siaga", fg=TXT_MUTED, bg="#1E293B")

    def auto_connect_wifi(self):
        self.log("Memindai seluruh HP di jaringan Wi-Fi (< 0.5s)...")
        self.lbl_footer_status.config(text=self.tr("scanning"))
        self.update()

        def scan_and_connect():
            found_endpoints = []
            mdns_out = self._run_cmd([ADB_BIN, "mdns", "services"])
            mdns_matches = re.findall(r'(\d+\.\d+\.\d+\.\d+:\d+)', mdns_out)
            found_endpoints.extend(mdns_matches)

            local_ip = get_local_ip()
            prefix = ".".join(local_ip.split(".")[:3]) + "."
            arp_out = self._run_cmd(["arp", "-a"])
            arp_ips = re.findall(r'(' + re.escape(prefix) + r'\d+)', arp_out)
            candidate_ips = set()
            for ip in arp_ips:
                if not ip.endswith(".1") and not ip.endswith(".255") and ip != local_ip:
                    candidate_ips.add(ip)

            manual_ip = self.ent_ip.get().strip()
            if manual_ip:
                candidate_ips.add(manual_ip.split(":")[0])

            test_ports = [5555, 33555, 37243, 41235, 44889, 45275]
            def test_sock(tip, tport):
                s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                s.settimeout(0.12)
                try:
                    if s.connect_ex((tip, tport)) == 0:
                        return f"{tip}:{tport}"
                except Exception:
                    pass
                finally:
                    s.close()
                return None

            with concurrent.futures.ThreadPoolExecutor(max_workers=20) as executor:
                futures = []
                for ip in candidate_ips:
                    for port in test_ports:
                        futures.append(executor.submit(test_sock, ip, port))
                for f in concurrent.futures.as_completed(futures):
                    res = f.result()
                    if res and res not in found_endpoints:
                        found_endpoints.append(res)

            connected_count = 0
            for ep in set(found_endpoints):
                res = self._run_cmd([ADB_BIN, "connect", ep])
                if "connected to" in res.lower() or "already connected" in res.lower():
                    connected_count += 1
                    self.log(f"Tersambung ke {ep}!")

            self.after(0, self.check_device_status)

            if connected_count > 0:
                self.after(0, lambda: self.log(f"Selesai! {connected_count} HP tersambung otomatis via Wi-Fi."))
            else:
                self.after(0, lambda: messagebox.showinfo(
                    "Info Sambungan Wi-Fi",
                    "Tidak ada HP baru yang ditemukan.\n\n"
                    "Tips Cepat:\n"
                    "1. Pastikan Debugging Nirkabel di HP Android Anda AKTIF.\n"
                    "2. Jika pertama kali, klik '🔑 Pairing PIN 6-Digit' untuk memasangkan HP.\n"
                    "3. Atau colok kabel USB sebentar lalu klik 'Switch Wi-Fi via USB'."
                ))

        threading.Thread(target=scan_and_connect, daemon=True).start()

    def connect_manual_ip(self):
        raw = self.ent_ip.get().strip()
        if not raw:
            messagebox.showwarning("IP Kosong", "Masukkan IP HP terlebih dahulu (misal: 192.168.1.7).")
            return

        target = raw if ":" in raw else f"{raw}:5555"
        self.log(f"Menyambungkan manual ke {target}...")

        def _conn():
            res = self._run_cmd([ADB_BIN, "connect", target])
            self.log(res)
            self.after(0, self.check_device_status)
            if "connected to" in res.lower() or "already connected" in res.lower():
                self.after(0, lambda: messagebox.showinfo("Tersambung", f"Berhasil tersambung ke {target}!"))
            else:
                self.after(0, lambda: messagebox.showerror("Gagal", f"Gagal menyambung ke {target}:\n{res}"))

        threading.Thread(target=_conn, daemon=True).start()

    def enable_tcpip_usb(self):
        self.log("Mengaktifkan mode Wi-Fi via USB...")
        res = self._run_cmd([ADB_BIN, "tcpip", "5555"])
        if "restarting in TCP mode port: 5555" in res or res == "":
            messagebox.showinfo(
                "Mode Wi-Fi Siap!", 
                "Mode Wi-Fi berhasil diaktifkan pada port 5555!\n\nKabel USB sudah aman DICABUT, lalu klik 'PINDAI & SAMBUNGKAN SEMUA HP'."
            )
            self.log("Port 5555 aktif. Kabel USB sudah bisa dicabut.")
            self.auto_connect_wifi()
        else:
            messagebox.showerror(
                "Gagal", 
                f"Pastikan kabel USB tercolok ke HP dengan USB Debugging aktif.\nRespon:\n{res}"
            )

    def open_qr_connect_dialog(self):
        t = self.theme
        qr_win = tk.Toplevel(self)
        qr_win.title(self.tr("qr_title"))
        qr_win.geometry("480x640")
        qr_win.resizable(False, False)
        qr_win.configure(bg=t["BG_APP"])
        qr_win.transient(self)
        qr_win.grab_set()

        header_f = tk.Frame(qr_win, bg=t["BG_APP"])
        header_f.pack(fill="x", padx=20, pady=(16, 10))

        tk.Label(header_f, text="SAMBUNGKAN VIA KODE QR", font=("Segoe UI", 13, "bold"), fg=t["TXT_BLACK"], bg=t["BG_APP"]).pack(anchor="w")
        tk.Label(header_f, text="Pilih metode sambungan di bawah lalu arahkan kamera HP ke layar:", font=("Segoe UI", 8), fg=t["TXT_MUTED"], bg=t["BG_APP"]).pack(anchor="w", pady=(2, 0))

        tab_row = tk.Frame(qr_win, bg=t["BG_APP"])
        tab_row.pack(fill="x", padx=20, pady=(0, 10))

        btn_tab1 = FlatOutlineButton(tab_row, text=self.tr("qr_tab_web"), font=("Segoe UI", 8, "bold"), pady=6)
        btn_tab1.pack(side="left", fill="x", expand=True, padx=(0, 3))

        btn_tab2 = FlatOutlineButton(tab_row, text="⚡ ADB Wireless Debugging", font=("Segoe UI", 8, "bold"), pady=6)
        btn_tab2.pack(side="right", fill="x", expand=True, padx=(3, 0))

        card = tk.Frame(qr_win, bg=t["BG_CARD"], highlightbackground=t["BD_CARD"], highlightthickness=1, padx=16, pady=12)
        card.pack(fill="both", expand=True, padx=20, pady=(0, 12))

        qr_box = tk.Label(card, bg="#FFFFFF", relief="solid", bd=1)
        qr_box.pack(pady=(4, 8))

        lbl_desc = tk.Label(card, text="", font=("Segoe UI", 9), fg=t["TXT_DARK"], bg=t["BG_CARD"], justify="center", wraplength=400)
        lbl_desc.pack(pady=(0, 8))

        badge_row = tk.Frame(card, bg=t["BG_CARD"])
        badge_row.pack(fill="x", pady=(0, 8))

        lbl_info_badge = tk.Label(
            badge_row, 
            text="", 
            font=("Consolas", 9, "bold"), 
            fg=t["TXT_BLACK"], 
            bg=t["BG_APP"], 
            relief="solid", 
            bd=1, 
            padx=10, 
            pady=4
        )
        lbl_info_badge.pack(side="left", fill="x", expand=True, padx=(0, 6))

        btn_action_aux = FlatOutlineButton(badge_row, text="Salin", font=("Segoe UI", 8, "bold"), padx=10, pady=3)
        btn_action_aux.pack(side="right")

        extra_box = tk.Frame(card, bg=t["BG_APP"], highlightbackground=t["BD_CARD"], highlightthickness=1, padx=10, pady=8)
        extra_box.pack(fill="x", pady=(2, 2))

        lbl_extra_status = tk.Label(extra_box, text="Mengecek jaringan...", font=("Segoe UI", 8, "bold"), fg=t["TXT_MUTED"], bg=t["BG_APP"])
        lbl_extra_status.pack(anchor="w")

        btn_extra_action = SolidHeroButton(extra_box, text="Pindai & Sambungkan Otomatis", font=("Segoe UI", 9, "bold"), pady=6)
        btn_extra_action.pack(fill="x", pady=(6, 0))

        local_ip = get_local_ip()
        web_url = f"http://{local_ip}:5000"

        rand_pin = "".join(random.choices(string.digits, k=6))
        adb_qr_str = f"WIFI:T:ADB;S:scrcpy-hype10;P:{rand_pin};;"

        qr_images = {}

        def make_qr_image(data_text):
            qr = qrcode.QRCode(box_size=5, border=2)
            qr.add_data(data_text)
            qr.make(fit=True)
            pil_img = qr.make_image(fill_color="black", back_color="white")
            return ImageTk.PhotoImage(pil_img)

        qr_images["web"] = make_qr_image(web_url)
        qr_images["adb"] = make_qr_image(adb_qr_str)

        def copy_clip(val):
            qr_win.clipboard_clear()
            qr_win.clipboard_append(val)
            self.log(f"Berhasil disalin: {val}")

        def show_tab_web():
            btn_tab1.configure(bg=t["HERO_BG"], fg=t["HERO_FG"])
            btn_tab2.configure(bg=t["BTN_OUTLINE_BG"], fg=t["BTN_OUTLINE_FG"])

            qr_box.configure(image=qr_images["web"])
            lbl_desc.configure(
                text=self.tr("qr_hint")
            )
            lbl_info_badge.configure(text=web_url)
            btn_action_aux.configure(text="Salin URL", command=lambda: copy_clip(web_url))

            lbl_extra_status.configure(text="● Server Remote Layar Laptop aktif pada Port 5000 (Rust Native).", fg="#166534" if t["name"] == "light" else "#34D399")
            btn_extra_action.configure(
                text="Buka di Browser Laptop", 
                command=lambda: os.system(f"start {web_url}")
            )

        def show_tab_adb():
            btn_tab2.configure(bg=t["HERO_BG"], fg=t["HERO_FG"])
            btn_tab1.configure(bg=t["BTN_OUTLINE_BG"], fg=t["BTN_OUTLINE_FG"])

            qr_box.configure(image=qr_images["adb"])
            lbl_desc.configure(
                text="Buka HP: Opsi Pengembang -> Debugging Nirkabel -> 'Sambungkan perangkat dengan kode QR', lalu arahkan kamera ke QR di atas."
            )
            lbl_info_badge.configure(text=f"PIN Pairing: {rand_pin}")
            btn_action_aux.configure(text="Salin PIN", command=lambda: copy_clip(rand_pin))

            do_scan_mdns()

        def do_scan_mdns():
            lbl_extra_status.configure(text="🔍 Memindai layanan ADB di jaringan Wi-Fi...", fg=t["TXT_MUTED"])
            qr_win.update()

            def bg_scan():
                out = self._run_cmd([ADB_BIN, "mdns", "services"])
                detected = []
                for line in out.splitlines():
                    parts = line.split()
                    if len(parts) >= 3 and "_adb._tcp" in line:
                        detected.append((parts[0], parts[1], parts[2]))

                if detected:
                    name, s_type, hostport = detected[0]
                    lbl_extra_status.after(0, lambda: lbl_extra_status.configure(
                        text=f"✓ HP Terdeteksi via mDNS: {hostport}", fg="#166534" if t["name"] == "light" else "#34D399"
                    ))
                    btn_extra_action.after(0, lambda: btn_extra_action.configure(
                        text=f"Sambungkan ke {hostport}", 
                        command=lambda: connect_and_close(hostport)
                    ))
                else:
                    dev_out = self._run_cmd([ADB_BIN, "devices", "-l"])
                    cur_ip = self.ent_ip.get().strip().split(":")[0] or "192.168.1.2"
                    if f"{cur_ip}:5555" in dev_out:
                        lbl_extra_status.after(0, lambda: lbl_extra_status.configure(
                            text=f"✓ HP Siap di {cur_ip}:5555!", fg="#166534" if t["name"] == "light" else "#34D399"
                        ))
                        btn_extra_action.after(0, lambda: btn_extra_action.configure(
                            text="Buka Layar HP Sekarang", 
                            command=lambda: connect_and_close(f"{cur_ip}:5555")
                        ))
                    else:
                        lbl_extra_status.after(0, lambda: lbl_extra_status.configure(
                            text="HP belum terdeteksi. Pastikan 'Debugging Nirkabel' sudah ON.", fg="#DC2626"
                        ))
                        btn_extra_action.after(0, lambda: btn_extra_action.configure(
                            text="Pindai Ulang Jaringan", 
                            command=do_scan_mdns
                        ))

            threading.Thread(target=bg_scan, daemon=True).start()

        def connect_and_close(target_hostport):
            self.log(f"Menyambungkan ke {target_hostport}...")
            res = self._run_cmd([ADB_BIN, "connect", target_hostport])
            self.log(res)
            self.check_device_status()
            qr_win.destroy()
            if "connected to" in res.lower() or "already connected" in res.lower():
                self.launch_scrcpy()

        btn_tab1.configure(command=show_tab_web)
        btn_tab2.configure(command=show_tab_adb)
        show_tab_web()

    def open_pair_dialog(self):
        pair_win = tk.Toplevel(self)
        pair_win.title("Pairing PIN 6-Digit (Wireless ADB)")
        pair_win.geometry("420x290")
        pair_win.resizable(False, False)
        pair_win.configure(bg=BG_APP)
        pair_win.transient(self)
        pair_win.grab_set()

        tk.Label(pair_win, text="PAIRING WIRELESS ADB (PIN 6-DIGIT)", font=("Segoe UI", 11, "bold"), fg=TXT_BLACK, bg=BG_APP).pack(pady=(16, 2))
        tk.Label(
            pair_win, 
            text="Di HP: Opsi Pengembang -> Debugging Nirkabel -> 'Sambungkan dengan kode penyambungan'.", 
            font=("Segoe UI", 8), 
            fg=TXT_MUTED, 
            bg=BG_APP,
            wraplength=380,
            justify="center"
        ).pack(pady=(0, 10))

        form = tk.Frame(pair_win, bg=BG_CARD, highlightbackground=BD_CARD, highlightthickness=1, padx=16, pady=12)
        form.pack(fill="x", padx=20, pady=(0, 12))

        tk.Label(form, text="IP HP:", font=("Segoe UI", 8, "bold"), fg=TXT_MUTED, bg=BG_CARD).grid(row=0, column=0, sticky="w", pady=4)
        ent_p_ip = tk.Entry(form, bg=BG_INPUT, fg="#FFFFFF", insertbackground="#38BDF8", relief="solid", bd=1, font=("Consolas", 9, "bold"))
        ent_p_ip.grid(row=0, column=1, sticky="ew", padx=6, pady=4)
        cur_ip = self.ent_ip.get().strip().split(":")[0]
        ent_p_ip.insert(0, cur_ip if cur_ip else "192.168.1.")

        tk.Label(form, text="Port Pairing:", font=("Segoe UI", 8, "bold"), fg=TXT_MUTED, bg=BG_CARD).grid(row=1, column=0, sticky="w", pady=4)
        ent_p_port = tk.Entry(form, bg=BG_INPUT, fg="#FFFFFF", insertbackground="#38BDF8", relief="solid", bd=1, font=("Consolas", 9, "bold"))
        ent_p_port.grid(row=1, column=1, sticky="ew", padx=6, pady=4)

        tk.Label(form, text="Kode 6-Digit:", font=("Segoe UI", 8, "bold"), fg=TXT_MUTED, bg=BG_CARD).grid(row=2, column=0, sticky="w", pady=4)
        ent_code = tk.Entry(form, bg=BG_INPUT, fg="#FFFFFF", insertbackground="#38BDF8", relief="solid", bd=1, font=("Consolas", 10, "bold"))
        ent_code.grid(row=2, column=1, sticky="ew", padx=6, pady=4)

        form.columnconfigure(1, weight=1)

        def do_pair():
            ip = ent_p_ip.get().strip()
            port = ent_p_port.get().strip()
            code = ent_code.get().strip()

            if not ip or not port or not code:
                messagebox.showwarning("Kurang Lengkap", "Silakan masukkan IP HP, Port Pairing, dan Kode PIN 6-Digit dari layar HP.")
                return

            btn_submit.configure(state="disabled", text="Memasangkan...")
            pair_win.update()

            def _bg_pair():
                res = self._run_cmd([ADB_BIN, "pair", f"{ip}:{port}", code])
                if "Successfully paired" in res or "already paired" in res.lower():
                    self.log(f"Berhasil pairing ke {ip}:{port}!")
                    pair_win.destroy()
                    self.ent_ip.delete(0, tk.END)
                    self.ent_ip.insert(0, ip)
                    self.auto_connect_wifi()
                    messagebox.showinfo("Pairing Berhasil!", f"HP di {ip} berhasil dipasangkan!\nSistem langsung menyambungkan ADB...")
                else:
                    btn_submit.after(0, lambda: btn_submit.configure(state="normal", text="Pasangkan Sekarang (adb pair)"))
                    messagebox.showerror("Gagal Pairing", f"Gagal memasangkan ke {ip}:{port}.\nRespon ADB:\n{res}\n\nPastikan layar pairing di HP tidak ditutup!")

            threading.Thread(target=_bg_pair, daemon=True).start()

        btn_submit = SolidHeroButton(pair_win, text="Pasangkan Sekarang (adb pair)", font=("Segoe UI", 9, "bold"), padx=16, pady=7, command=do_pair)
        btn_submit.pack(pady=4)

    def restart_adb(self):
        self.log("Merestart ADB Server...")
        self._run_cmd([ADB_BIN, "kill-server"])
        self._run_cmd([ADB_BIN, "start-server"])
        self.check_device_status()
        self.log("ADB Server berhasil di-restart.")

    def _watchdog_loop(self):
        while self.is_monitoring:
            try:
                if not self.winfo_exists():
                    break
                self.check_device_status()
            except Exception:
                pass
            time.sleep(5.0 if self.is_scrcpy_running() else 3.0)

if __name__ == "__main__":
    app = ScrcpyMinimalistApp()
    app.mainloop()
