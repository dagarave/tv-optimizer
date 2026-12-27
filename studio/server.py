#!/usr/bin/env python3
"""
TV Optimizer Studio v2.2 - Local ADB Bridge & Web Server
Zero external dependencies (Python 3 standard library only).
"""
import base64
import datetime
import json
import mimetypes
import os
import shlex
import subprocess
import tempfile
import threading
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
WEB_DIR = os.path.join(BASE_DIR, "web")
DATA_DIR = os.path.join(BASE_DIR, "data")
PROFILES_DIR = os.path.join(DATA_DIR, "profiles")
WALLPAPERS_DIR = os.path.join(DATA_DIR, "wallpapers")
BACKUPS_DIR = os.path.join(DATA_DIR, "backups")
CONFIG_FILE = os.path.join(DATA_DIR, "config.json")
PORT = 8765

for d in (PROFILES_DIR, WALLPAPERS_DIR, BACKUPS_DIR):
    os.makedirs(d, exist_ok=True)

DEFAULT_CONFIG = {
    "tv_ip": "",
    "adb_path": "adb",
    "lang": "es",
    "wallpaper_mode": "Dusk",
    "dim": 35,
    "subtitle": "",
    "clock": "auto",
    "clockpos": "left",
    "quick": [],
    "autotv": False,
    "apps": []
}

def load_config():
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                return {**DEFAULT_CONFIG, **data}
        except Exception:
            pass
    return dict(DEFAULT_CONFIG)

def save_config(new_data):
    cfg = load_config()
    cfg.update(new_data)
    with open(CONFIG_FILE, "w", encoding="utf-8") as f:
        json.dump(cfg, f, ensure_ascii=False, indent=2)
    return cfg

def run_adb(args_list, adb_path=None, timeout=30):
    exe = (adb_path or load_config().get("adb_path") or "adb").strip().strip('"')
    cmd = [exe] + args_list
    try:
        proc = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
            creationflags=subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0
        )
        out = (proc.stdout or "") + ("\n" + proc.stderr if proc.stderr else "")
        return {"ok": proc.returncode == 0, "code": proc.returncode, "output": out.strip(), "cmd": " ".join(cmd)}
    except FileNotFoundError:
        return {"ok": False, "code": -1, "output": f"ADB executable not found: {exe}", "cmd": " ".join(cmd)}
    except subprocess.TimeoutExpired:
        return {"ok": False, "code": -2, "output": "Command timed out.", "cmd": " ".join(cmd)}
    except Exception as e:
        return {"ok": False, "code": -3, "output": str(e), "cmd": " ".join(cmd)}


KNOWN_APP_LABELS = {
    "com.google.android.youtube.tv": "YouTube",
    "com.netflix.ninja": "Netflix",
    "com.amazon.amazonvideo.livingroom": "Prime Video",
    "com.disney.disneyplus": "Disney+",
    "com.wbd.stream": "Max",
    "com.hbo.hbonow": "HBO",
    "com.plexapp.android": "Plex",
    "org.xbmc.kodi": "Kodi",
    "com.spotify.tv.android": "Spotify",
    "com.movistarplus.androidtv": "Movistar+",
    "es.rtve.rtveplay.tv": "RTVE Play",
    "com.atresplayer.tv": "Atresplayer",
    "com.mitele.androidtv": "Mitele",
    "com.mediatek.wwtv.tvcenter": "TV / TDT",
    "com.dazn": "DAZN",
    "com.apple.atve.androidtv.appletv": "Apple TV",
    "com.skyshowtime.skyshowtime.google": "SkyShowtime",
    "com.filmin.androidtv": "Filmin",
    "tv.twitch.android.app": "Twitch",
    "com.teamsmart.videomanager.tv": "SmartTube",
    "com.liskovsoft.smarttubetv.beta": "SmartTube Beta",
    "com.vodafone.vtv.atv.es": "Vodafone TV",
    "com.orange.tv.es": "Orange TV",
    "com.tivimate.player": "TiviMate",
    "ar.tvplayer.tv": "TiviMate",
    "org.videolan.vlc": "VLC",
    "com.stremio.one": "Stremio",
    "com.jellyfin.androidtv": "Jellyfin",
    "com.google.android.play.games": "Play Games",
}

SKIP_TV_APPS = {
    "com.optimizer.tvhome",
    "com.ansub.tvhome",
    "com.google.android.tvlauncher",
    "com.google.android.apps.tv.launcherx",
    "com.google.android.leanbacklauncher",
    "com.android.tv.settings",
    "com.android.vending",
    "com.mitv.tvhome.atv",
}

def nice_app_label(pkg):
    if pkg in KNOWN_APP_LABELS:
        return KNOWN_APP_LABELS[pkg]
    parts = [p for p in pkg.split(".") if p not in ("com", "org", "net", "es", "tv", "android", "androidtv", "google", "app")]
    name = parts[-1] if parts else pkg.split(".")[-1]
    return name.capitalize()

def query_real_tv_apps(adb_path=None):
    pkgs = []
    seen = set()
    r = run_adb(["shell", "cmd", "package", "query-activities", "--brief", "-a", "android.intent.action.MAIN", "-c", "android.intent.category.LEANBACK_LAUNCHER"], adb_path=adb_path)
    if r["ok"]:
        for line in r["output"].splitlines():
            line = line.strip()
            if "/" in line and not line.startswith("priority"):
                pkg = line.split("/")[0].strip()
                if pkg and pkg not in seen and pkg not in SKIP_TV_APPS:
                    seen.add(pkg)
                    pkgs.append(pkg)
    if not pkgs:
        r2 = run_adb(["shell", "pm", "list", "packages", "-3"], adb_path=adb_path)
        if not r2["ok"]:
            return {"ok": False, "output": r2["output"], "apps": []}
        for line in r2["output"].splitlines():
            if line.startswith("package:"):
                pkg = line.replace("package:", "").strip()
                if pkg and pkg not in seen and pkg not in SKIP_TV_APPS:
                    seen.add(pkg)
                    pkgs.append(pkg)
    apps = [{"pkg": p, "label": nice_app_label(p)} for p in pkgs]
    return {"ok": True, "apps": apps, "output": f"Found {len(apps)} real TV apps."}

class StudioHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

    def send_json(self, data, status=200):
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(body)

    def read_json(self):
        length = int(self.headers.get("Content-Length", 0))
        raw = self.rfile.read(length) if length > 0 else b"{}"
        return json.loads(raw.decode("utf-8"))

    def do_OPTIONS(self):
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()

    def do_GET(self):
        parsed = urlparse(self.path)
        path = parsed.path

        if path == "/api/ping":
            return self.send_json({"ok": True, "version": "2.2.0"})

        if path == "/api/config":
            return self.send_json(load_config())

        if path == "/api/profiles":
            profiles = []
            for fname in sorted(os.listdir(PROFILES_DIR)):
                if fname.endswith(".json"):
                    try:
                        with open(os.path.join(PROFILES_DIR, fname), "r", encoding="utf-8") as f:
                            profiles.append(json.load(f))
                    except Exception:
                        pass
            return self.send_json({"profiles": profiles})

        if path == "/api/backups":
            items = []
            for fname in sorted(os.listdir(BACKUPS_DIR), reverse=True):
                if fname.endswith(".json"):
                    fpath = os.path.join(BACKUPS_DIR, fname)
                    try:
                        with open(fpath, "r", encoding="utf-8") as f:
                            meta = json.load(f)
                        items.append({
                            "filename": fname,
                            "created_at": meta.get("created_at", ""),
                            "model": meta.get("model", "Unknown TV"),
                            "disabled_count": len(meta.get("disabled_packages", [])),
                            "home": meta.get("default_home", "")
                        })
                    except Exception:
                        pass
            return self.send_json({"backups": items})

        if path == "/":
            path = "/index.html"
        rel = path.lstrip("/")
        full_path = os.path.normpath(os.path.join(WEB_DIR, rel))
        if not full_path.startswith(WEB_DIR) or not os.path.isfile(full_path):
            self.send_error(404, "Not found")
            return

        mime, _ = mimetypes.guess_type(full_path)
        with open(full_path, "rb") as f:
            content = f.read()
        self.send_response(200)
        self.send_header("Content-Type", mime or "application/octet-stream")
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        self.wfile.write(content)

    def do_POST(self):
        parsed = urlparse(self.path)
        path = parsed.path

        try:
            body = self.read_json()
        except Exception as e:
            return self.send_json({"ok": False, "output": f"Invalid JSON: {e}"}, 400)

        if path == "/api/config":
            cfg = save_config(body)
            return self.send_json({"ok": True, "config": cfg})

        if path == "/api/tv_apps":
            adb_path = body.get("adb_path")
            return self.send_json(query_real_tv_apps(adb_path=adb_path))

        if path == "/api/device_info":
            adb_path = body.get("adb_path")
            brand = run_adb(["shell", "getprop", "ro.product.manufacturer"], adb_path=adb_path)
            if not brand["ok"]:
                return self.send_json({"ok": False, "output": brand["output"]})
            model = run_adb(["shell", "getprop", "ro.product.model"], adb_path=adb_path)
            ver = run_adb(["shell", "getprop", "ro.build.version.release"], adb_path=adb_path)
            return self.send_json({
                "ok": True,
                "brand": brand["output"].strip(),
                "model": model["output"].strip(),
                "android": ver["output"].strip()
            })

        if path == "/api/adb":
            args = body.get("args")
            raw_cmd = body.get("raw")
            adb_path = body.get("adb_path")
            if raw_cmd:
                parts = shlex.split(raw_cmd, posix=(os.name != "nt"))
                if parts and ("adb" in os.path.basename(parts[0]).lower()):
                    parts = parts[1:]
                args = parts
            if not args:
                return self.send_json({"ok": False, "output": "No command provided"}, 400)
            res = run_adb(args, adb_path=adb_path, timeout=body.get("timeout", 30))
            return self.send_json(res)

        if path == "/api/backup/create":
            adb_path = body.get("adb_path")
            model_r = run_adb(["shell", "getprop", "ro.product.model"], adb_path=adb_path)
            if not model_r["ok"]:
                return self.send_json({"ok": False, "output": f"Cannot reach TV: {model_r['output']}"})
            dis_r = run_adb(["shell", "pm", "list", "packages", "-d"], adb_path=adb_path)
            ena_r = run_adb(["shell", "pm", "list", "packages", "-e"], adb_path=adb_path)
            home_r = run_adb(["shell", "cmd", "package", "resolve-activity", "--brief", "-c", "android.intent.category.HOME", "-a", "android.intent.action.MAIN"], adb_path=adb_path)

            disabled = [l.replace("package:", "").strip() for l in dis_r["output"].splitlines() if l.startswith("package:")]
            enabled = [l.replace("package:", "").strip() for l in ena_r["output"].splitlines() if l.startswith("package:")]
            home_lines = [l.strip() for l in home_r["output"].splitlines() if "/" in l]
            default_home = home_lines[-1] if home_lines else ""

            ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            fname = f"backup_{ts}.json"
            snapshot = {
                "created_at": datetime.datetime.now().isoformat(timespec="seconds"),
                "model": model_r["output"].strip() or "Android TV",
                "default_home": default_home,
                "disabled_packages": sorted(disabled),
                "enabled_packages": sorted(enabled)
            }
            with open(os.path.join(BACKUPS_DIR, fname), "w", encoding="utf-8") as f:
                json.dump(snapshot, f, ensure_ascii=False, indent=2)
            return self.send_json({"ok": True, "filename": fname, "output": f"Backup saved: studio/data/backups/{fname} ({len(disabled)} disabled, {len(enabled)} enabled)"})

        if path == "/api/backup/restore":
            fname = os.path.basename(body.get("filename", ""))
            adb_path = body.get("adb_path")
            fpath = os.path.join(BACKUPS_DIR, fname)
            if not os.path.isfile(fpath):
                return self.send_json({"ok": False, "output": "Backup file not found"}, 404)
            with open(fpath, "r", encoding="utf-8") as f:
                snap = json.load(f)

            logs = []
            cur_dis_r = run_adb(["shell", "pm", "list", "packages", "-d"], adb_path=adb_path)
            cur_dis = set(l.replace("package:", "").strip() for l in cur_dis_r["output"].splitlines() if l.startswith("package:"))
            snap_ena = set(snap.get("enabled_packages", []))
            for pkg in sorted(cur_dis.intersection(snap_ena)):
                r = run_adb(["shell", "pm", "enable", "--user", "0", pkg], adb_path=adb_path)
                logs.append(f"enable {pkg}: {'OK' if r['ok'] else r['output']}")

            for stock in ("com.google.android.tvlauncher", "com.google.android.apps.tv.launcherx"):
                if stock in snap_ena:
                    r = run_adb(["shell", "cmd", "package", "install-existing", stock], adb_path=adb_path)
                    logs.append(f"install-existing {stock}: {'OK' if r['ok'] else r['output']}")

            if snap.get("default_home"):
                r = run_adb(["shell", "cmd", "package", "set-home-activity", snap["default_home"]], adb_path=adb_path)
                logs.append(f"set-home {snap['default_home']}: {'OK' if r['ok'] else r['output']}")

            return self.send_json({"ok": True, "output": "\n".join(logs) or "TV already matches backup state."})

        if path == "/api/upload_wallpaper":
            data_url = body.get("image_data", "")
            adb_path = body.get("adb_path")
            if "," in data_url:
                data_url = data_url.split(",", 1)[1]
            try:
                img_bytes = base64.b64decode(data_url)
            except Exception as e:
                return self.send_json({"ok": False, "output": f"Base64 error: {e}"}, 400)

            local_wp = os.path.join(WALLPAPERS_DIR, "fondo_tv.png")
            with open(local_wp, "wb") as f:
                f.write(img_bytes)

            res = run_adb(["push", local_wp, "/sdcard/Pictures/fondo_tv.png"], adb_path=adb_path, timeout=45)
            return self.send_json(res)

        if path == "/api/install_apk":
            apk_b64 = body.get("apk_data", "")
            filename = body.get("filename", "app.apk")
            adb_path = body.get("adb_path")
            if "," in apk_b64:
                apk_b64 = apk_b64.split(",", 1)[1]
            try:
                apk_bytes = base64.b64decode(apk_b64)
            except Exception as e:
                return self.send_json({"ok": False, "output": f"Base64 error: {e}"}, 400)

            tmp_dir = tempfile.mkdtemp(prefix="tvopt_apk_")
            tmp_apk = os.path.join(tmp_dir, os.path.basename(filename))
            try:
                with open(tmp_apk, "wb") as f:
                    f.write(apk_bytes)
                res = run_adb(["install", "-r", tmp_apk], adb_path=adb_path, timeout=120)
            finally:
                try:
                    os.remove(tmp_apk)
                    os.rmdir(tmp_dir)
                except Exception:
                    pass
            return self.send_json(res)

        self.send_json({"ok": False, "output": "Unknown endpoint"}, 404)

def main():
    url = f"http://localhost:{PORT}"
    print("=" * 50)
    print(f"  TV Optimizer Studio v2.2 running at: {url}")
    print("  Keep this window open while using the web app.")
    print("  Press Ctrl+C to stop.")
    print("=" * 50)
    server = ThreadingHTTPServer(("127.0.0.1", PORT), StudioHandler)
    threading.Timer(0.8, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down TV Optimizer Studio...")
        server.server_close()

if __name__ == "__main__":
    main()
