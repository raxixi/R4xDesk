import os
import sys
import subprocess
import threading
import time
import socket
import json
import urllib.request
import psutil
from http.server import HTTPServer, BaseHTTPRequestHandler

BASE_DIR = r"C:\src\scrcpy"
ADB_BIN = os.path.join(BASE_DIR, "adb.exe")
SCRCPY_BIN = os.path.join(BASE_DIR, "scrcpy.exe")
WEB_DIR = os.path.join(BASE_DIR, "web")
INDEX_HTML = os.path.join(WEB_DIR, "index.html")
TAILWIND_JS = os.path.join(WEB_DIR, "tailwind.js")
PROFILE_DIR = os.path.join(BASE_DIR, "chrome_profile")

CHROME_BIN = r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"
PORT = 38765

def run_adb(cmd_list):
    try:
        res = subprocess.run([ADB_BIN] + cmd_list, capture_output=True, text=True, creationflags=subprocess.CREATE_NO_WINDOW)
        return res.stdout.strip()
    except Exception as e:
        return str(e)

_scrcpy_proc = None

def get_scrcpy_metrics():
    global _scrcpy_proc
    if _scrcpy_proc is not None:
        try:
            if _scrcpy_proc.is_running() and _scrcpy_proc.name().lower() == "scrcpy.exe":
                rss_mb = round(_scrcpy_proc.memory_info().rss / (1024 * 1024), 1)
                cpu_pct = round(_scrcpy_proc.cpu_percent(interval=None), 1)
                return {"running": True, "ram": f"RAM {rss_mb} MB", "cpu": f"CPU {cpu_pct}%"}
        except Exception:
            _scrcpy_proc = None

    for p in psutil.process_iter(['name']):
        try:
            if p.name().lower() == "scrcpy.exe":
                _scrcpy_proc = p
                _scrcpy_proc.cpu_percent(interval=None)
                rss_mb = round(_scrcpy_proc.memory_info().rss / (1024 * 1024), 1)
                return {"running": True, "ram": f"RAM {rss_mb} MB", "cpu": "CPU < 1%"}
        except Exception:
            pass

    _scrcpy_proc = None
    return {"running": False, "ram": "RAM 0 MB", "cpu": "CPU 0%"}

def is_scrcpy_running():
    try:
        out = subprocess.run(["tasklist", "/FI", "IMAGENAME eq scrcpy.exe", "/NH"], capture_output=True, text=True, creationflags=subprocess.CREATE_NO_WINDOW)
        return "scrcpy.exe" in out.stdout.lower()
    except Exception:
        return False

def get_connected_device():
    output = run_adb(["devices", "-l"])
    lines = [l.strip() for l in output.splitlines() if l.strip() and not l.startswith("*")]
    metrics = get_scrcpy_metrics()
    is_mirroring = metrics["running"] or is_scrcpy_running()

    devices = []
    for line in lines[1:]:
        parts = line.split()
        if len(parts) >= 2 and parts[1] == "device":
            device_id = parts[0]
            if "._adb" in device_id:
                continue
            model = "Android Device"
            for p in parts[2:]:
                if p.startswith("model:"):
                    model = p.replace("model:", "").replace("_", " ")
            conn_type = "wifi" if ":" in device_id else "usb"
            devices.append({
                "device_id": device_id,
                "model": model,
                "conn_type": conn_type
            })

    if devices:
        first = devices[0]
        return {
            "connected": True,
            "count": len(devices),
            "devices": devices,
            "device_id": first["device_id"],
            "model": first["model"],
            "conn_type": first["conn_type"],
            "is_mirroring": is_mirroring,
            "metrics": metrics
        }

    return {
        "connected": False,
        "count": 0,
        "devices": [],
        "device_id": "-",
        "model": "Perangkat Tidak Terdeteksi",
        "conn_type": "none",
        "is_mirroring": is_mirroring,
        "metrics": metrics
    }

class ReusableHTTPServer(HTTPServer):
    allow_reuse_address = True

class ScrcpyServerHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        return

    def _send_json(self, data, status=200):
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()
        self.wfile.write(json.dumps(data).encode("utf-8"))

    def do_OPTIONS(self):
        self._send_json({"ok": True})

    def do_GET(self):
        if self.path == "/api/status":
            self._send_json(get_connected_device())
        elif self.path in ("/rapscrcpy_icon.png", "/rapscrcpy_banner.png", "/favicon.ico"):
            fname = "rapscrcpy_icon.png" if ("icon" in self.path or "favicon" in self.path) else "rapscrcpy_banner.png"
            fpath = os.path.join(WEB_DIR, fname)
            if not os.path.exists(fpath):
                fpath = os.path.join(BASE_DIR, fname)
            if os.path.exists(fpath):
                with open(fpath, "rb") as f:
                    content = f.read()
                self.send_response(200)
                self.send_header("Content-Type", "image/png")
                self.end_headers()
                self.wfile.write(content)
            else:
                self.send_error(404, "image not found")
        elif self.path == "/tailwind.js":
            if os.path.exists(TAILWIND_JS):
                with open(TAILWIND_JS, "rb") as f:
                    content = f.read()
                self.send_response(200)
                self.send_header("Content-Type", "application/javascript; charset=utf-8")
                self.end_headers()
                self.wfile.write(content)
            else:
                self.send_error(404, "tailwind.js not found")
        else:
            if os.path.exists(INDEX_HTML):
                with open(INDEX_HTML, "rb") as f:
                    content = f.read()
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.end_headers()
                self.wfile.write(content)
            else:
                self.send_error(404, "index.html not found")

    def do_POST(self):
        content_length = int(self.headers.get("Content-Length", 0))
        post_data = self.rfile.read(content_length).decode("utf-8") if content_length > 0 else "{}"
        try:
            body = json.loads(post_data)
        except Exception:
            body = {}

        if self.path == "/api/mirror/start":
            dev = get_connected_device()
            if not dev["connected"]:
                self._send_json({"success": False, "message": "Tidak ada HP terdeteksi di ADB!"})
                return

            req_device_id = body.get("device_id")
            resolution = body.get("resolution", body.get("perf_mode", "720"))
            enable_audio = body.get("enable_audio", False)
            turn_screen_off = body.get("turn_screen_off", False)
            always_on_top = body.get("always_on_top", True)
            game_mode = body.get("game_mode", True)
            fullscreen = body.get("fullscreen", False)

            def build_args(dev_id, is_multi=False):
                args = [SCRCPY_BIN, "-s", dev_id, f"--window-title=RapScrcpy ({dev_id})"]
                res_str = str(resolution).lower()
                if res_str in ("720", "celeron", "light"):
                    args += ["-m", "1600", "-b", "4M", "--video-buffer=30"]
                elif res_str in ("1080", "hd"):
                    args += ["-m", "2400", "-b", "8M", "--video-buffer=20"]
                elif res_str in ("4k", "2160", "ultra", "max", "native"):
                    args += ["-m", "0", "-b", "16M", "--video-buffer=20"]
                else:
                    args += ["-m", "1600", "-b", "4M", "--video-buffer=30"]

                args += ["--max-fps=60", "--hwdec=auto", "--no-mouse-hover"]

                if not enable_audio:
                    args.append("--no-audio")

                if game_mode:
                    args.append("--keyboard=uhid")

                if fullscreen and not is_multi:
                    args.append("--fullscreen")
                if always_on_top and (not fullscreen or is_multi):
                    args.append("--always-on-top")
                if turn_screen_off:
                    args.append("--turn-screen-off")
                return args

            try:
                if req_device_id == "all" and len(dev["devices"]) > 1:
                    for d in dev["devices"]:
                        subprocess.Popen(build_args(d["device_id"], is_multi=True), creationflags=subprocess.CREATE_NO_WINDOW)
                    self._send_json({"success": True, "message": f"{len(dev['devices'])} HP berhasil dibuka!"})
                else:
                    target_id = req_device_id if req_device_id and req_device_id != "all" else dev["device_id"]
                    subprocess.Popen(build_args(target_id, is_multi=False), creationflags=subprocess.CREATE_NO_WINDOW)
                    self._send_json({"success": True, "message": "Scrcpy berhasil dibuka"})
            except Exception as e:
                self._send_json({"success": False, "message": str(e)})

        elif self.path == "/api/mirror/stop":
            try:
                subprocess.run(["taskkill", "/F", "/IM", "scrcpy.exe"], capture_output=True, creationflags=subprocess.CREATE_NO_WINDOW)
            except Exception:
                pass
            self._send_json({"success": True})

        elif self.path == "/api/wifi/autoconnect":
            import concurrent.futures
            import re
            found_endpoints = []
            mdns_out = run_adb(["mdns", "services"])
            mdns_matches = re.findall(r'(\d+\.\d+\.\d+\.\d+:\d+)', mdns_out)
            found_endpoints.extend(mdns_matches)

            # ARP candidates
            arp_out = subprocess.run(["arp", "-a"], capture_output=True, text=True, creationflags=subprocess.CREATE_NO_WINDOW).stdout
            arp_ips = re.findall(r'(192\.168\.1\.\d+)', arp_out)
            candidate_ips = set()
            for ip in arp_ips:
                if not ip.endswith(".1") and not ip.endswith(".255") and ip != "192.168.1.3":
                    candidate_ips.add(ip)

            req_ip = body.get("ip", "").strip()
            if req_ip:
                candidate_ips.add(req_ip.split(":")[0])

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

            conn_count = 0
            for ep in set(found_endpoints):
                res = run_adb(["connect", ep])
                if "connected to" in res.lower() or "already connected" in res.lower():
                    conn_count += 1

            if conn_count > 0:
                self._send_json({"success": True, "message": f"{conn_count} HP berhasil tersambung otomatis!"})
            else:
                self._send_json({"success": False, "message": "Tidak ada HP aktif terdeteksi. Aktifkan Debugging Nirkabel di HP."})

        elif self.path == "/api/wifi/tcpip":
            res = run_adb(["tcpip", "5555"])
            self._send_json({"success": True, "message": "Mode TCP/IP 5555 aktif. Kabel USB aman dicabut!"})

        elif self.path == "/api/wifi/pair":
            ip = body.get("ip", "192.168.1.2").strip()
            port = body.get("port", "").strip()
            code = body.get("code", "").strip()
            res = run_adb(["pair", f"{ip}:{port}", code])
            if "Successfully paired" in res:
                self._send_json({"success": True, "message": f"Berhasil pairing ke {ip}:{port}!"})
            else:
                self._send_json({"success": False, "message": f"Gagal pairing: {res}"})

        elif self.path == "/api/adb/restart":
            run_adb(["kill-server"])
            run_adb(["start-server"])
            self._send_json({"success": True, "message": "ADB Server telah dimulai ulang."})

        elif self.path == "/api/phone/power":
            run_adb(["shell", "input", "keyevent", "26"])
            self._send_json({"success": True})

        elif self.path == "/api/phone/nav":
            key = body.get("key", "")
            key_map = {"back": "4", "home": "3", "recents": "187"}
            if key in key_map:
                run_adb(["shell", "input", "keyevent", key_map[key]])
            self._send_json({"success": True})

        elif self.path == "/api/phone/app":
            app = body.get("app", "")
            if app == "dialer":
                run_adb(["shell", "am", "start", "-a", "android.intent.action.DIAL"])
            elif app == "browser":
                run_adb(["shell", "am", "start", "-a", "android.intent.action.VIEW", "-d", "https://google.com"])
            elif app == "camera":
                run_adb(["shell", "am", "start", "-a", "android.media.action.IMAGE_CAPTURE"])
            elif app == "settings":
                run_adb(["shell", "am", "start", "-a", "android.settings.SETTINGS"])
            self._send_json({"success": True})

        elif self.path == "/api/app/quit":
            self._send_json({"success": True})
            def delayed_exit():
                time.sleep(0.5)
                os._exit(0)
            threading.Thread(target=delayed_exit, daemon=True).start()
        else:
            self.send_error(404, "Endpoint not found")

def is_server_alive():
    try:
        req = urllib.request.urlopen(f"http://127.0.0.1:{PORT}/api/status", timeout=0.8)
        return req.getcode() == 200
    except Exception:
        return False

def open_app_window():
    app_url = f"http://127.0.0.1:{PORT}"
    os.makedirs(PROFILE_DIR, exist_ok=True)
    if os.path.exists(CHROME_BIN):
        subprocess.Popen([
            CHROME_BIN,
            f"--app={app_url}",
            f"--user-data-dir={PROFILE_DIR}",
            "--no-first-run",
            "--no-default-browser-check",
            "--window-size=1080,820",
            "--window-position=100,50"
        ], creationflags=subprocess.CREATE_NO_WINDOW)
    else:
        import webbrowser
        webbrowser.open(app_url)

if __name__ == "__main__":
    # Check if server is already running
    if is_server_alive():
        open_app_window()
        sys.exit(0)

    # Start server in background thread
    server = ReusableHTTPServer(("127.0.0.1", PORT), ScrcpyServerHandler)
    t = threading.Thread(target=server.serve_forever, daemon=True)
    t.start()

    # Wait until server is definitely responding (max 4s)
    for _ in range(20):
        if is_server_alive():
            break
        time.sleep(0.2)

    # Now open application window safely
    open_app_window()

    # Keep main thread alive
    while True:
        time.sleep(1)
