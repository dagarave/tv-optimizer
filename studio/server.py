#!/usr/bin/env python3
"""
TV Optimizer Studio v3.0.0 - Local Web Backend (Pure Python 3 stdlib)
Features:
- Hard-Lock protection for critical system, remote (CH LIST / Power / BT), and launcher packages
- 100% reversible debloat (pm disable-user --user 0 / pm enable --user 0; NEVER pm uninstall on system apps)
- Exact TV UI resolution detection (wm size, capped at 1920x1080) for low-RAM wallpapers
- Smart ADB wrapper: auto :5555, explicit -s <target>, auto-reconnect, unauthorized detection, shlex quoting
- Automatic INSTALL_FAILED_UPDATE_INCOMPATIBLE recovery + READ_EXTERNAL_STORAGE grant
- Binary search ("Modo Mitades") debloat isolator
- Real TV installed apps sync (LEANBACK_LAUNCHER + user apps)
"""

import base64
import datetime
import http.server
import json
import os
import re
import shlex
import shutil
import socketserver
import subprocess
import tempfile
import threading
import urllib.parse

VERSION = "3.0.0"
HOST = "127.0.0.1"
PORT = 8765

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
BACKUP_DIR = os.path.join(DATA_DIR, "backups")
os.makedirs(BACKUP_DIR, exist_ok=True)

STATE = {
    "target": "",
    "adb_path": None,
    "adb_version": "",
    "device_info": {},
}
STATE_LOCK = threading.Lock()

# ---------------------------------------------------------------------------
# HARD-LOCK: Packages that MUST NEVER be disabled or uninstalled
# ---------------------------------------------------------------------------
HARD_LOCK_UNIVERSAL = {
    "android": "Sistema operativo Android",
    "com.android.tv.settings": "Ajustes del televisor",
    "com.android.systemui": "Interfaz del sistema",
    "com.android.bluetooth": "Stack Bluetooth del mando",
    "com.android.providers.tv": "Base de datos de canales TDT",
    "com.android.providers.settings": "Proveedor de ajustes",
    "com.android.vending": "Google Play Store",
    "com.google.android.gms": "Google Play Services",
    "com.google.android.gsf": "Google Services Framework",
    "com.google.android.tungsten.setupwraith": "Configuración y contraseñas Wi-Fi",
    "com.google.android.inputmethod.latin": "Teclado en pantalla Gboard",
    "com.google.android.tv.remote.service": "Servicio de mando virtual / Android TV Remote",
    "com.android.tv.frameworkpackagestubs": "Stubs del framework TV",
    "com.android.networkstack": "Pila de red Wi-Fi/Ethernet",
}

HARD_LOCK_LAUNCHERS = {
    "com.google.android.tvlauncher": "Launcher oficial Android TV (mantener activo evita bloqueo Power/STR en Xiaomi)",
    "com.google.android.apps.tv.launcherx": "Launcher oficial Google TV (desactivarlo causa bootloop en Chromecast/Google TV)",
}

HARD_LOCK_BRANDS = {
    # Xiaomi / Redmi / Mi TV (MediaTek) - protege CH LIST, Power/STR, BT y TDT
    "com.mitv.tvhome.atv": "Xiaomi PatchWall / gestor de botón CH LIST y accesos del mando",
    "com.mitv.tvhome": "Xiaomi TV Home / accesos del mando",
    "com.mitv.dream": "Cadena de suspensión y salvapantallas Xiaomi (Power/Standby)",
    "com.xiaomi.mitv.aod.screensaver": "Salvapantallas AOD Xiaomi (Standby)",
    "com.xiaomi.mitv.hyper.screensaver": "Salvapantallas HyperOS Xiaomi (Standby)",
    "com.mi.bluetooth": "Servicio Bluetooth Xiaomi (mando y Wake-on-BLE)",
    "com.xiaomi.mitv.remotecontroller": "Controlador de mando Xiaomi (botones especiales)",
    "xiaomi.tvservice": "Servicio base de hardware Xiaomi TV",
    "com.mediatek.wwtv.tvcenter": "Sintonizador TDT y lista de canales MediaTek (CH LIST)",
    "com.mediatek.tvinput": "Entradas HDMI / TDT MediaTek",
    "com.mediatek.hotkey.dispatcher": "Despachador de teclas físicas MediaTek (CH LIST / TV / Input)",
    "com.xiaomi.mitv.updateservice": "Servicio de firmware/reposo estable en MiTV-MSSP2",
    # TCL
    "com.tcl.tv": "Sintonizador y control TV TCL",
    "com.tcl.settings": "Menú de imagen y sonido TCL",
    "com.tcl.miracast": "Proyección inalámbrica TCL",
    "com.talents.huanclientauth": "Arranque en placas TCL/CVTE",
    "com.cvte.tv": "Controlador placa CVTE",
    # Sony BRAVIA
    "com.sony.dtv.tvx": "Sintonizador TV Sony BRAVIA",
    "com.sony.dtv.settings": "Ajustes de imagen/sonido Sony",
    "com.sony.dtv.braviasync": "Control HDMI-CEC Bravia Sync",
    "com.sony.dtv.irblaster": "Emisor IR Sony",
    # Philips
    "org.droidtv.playtv": "Sintonizador TDT/HDMI Philips",
    "org.droidtv.settings": "Ajustes de TV Philips",
    "org.droidtv.ambilight": "Iluminación Ambilight Philips",
    "org.droidtv.rcu": "Controlador de mando Philips",
    # Hisense / Toshiba
    "com.hisense.tv.live": "Sintonizador TV Hisense",
    "com.hisense.tv.settings": "Ajustes Hisense",
    # Nvidia Shield
    "com.nvidia.shield.remote.server": "Servicio de mando Nvidia Shield",
    "com.nvidia.ControllerMapper": "Mapeador de mandos Shield",
}

ALL_HARD_LOCK = {}
ALL_HARD_LOCK.update(HARD_LOCK_UNIVERSAL)
ALL_HARD_LOCK.update(HARD_LOCK_LAUNCHERS)
ALL_HARD_LOCK.update(HARD_LOCK_BRANDS)

# Curated SAFE debloat profiles (all verified NOT to touch Power/CH LIST/BT/TDT/Wi-Fi)
DEBLOAT_PROFILES = {
    "universal": [
        {"pkg": "com.google.android.tvrecommendations", "name": "Recomendaciones y anuncios de inicio", "risk": "safe"},
        {"pkg": "com.google.android.leanbacklauncher.partnercustomizer", "name": "Personalizador de anuncios del fabricante", "risk": "safe"},
        {"pkg": "com.google.android.videos", "name": "Google TV / Películas antiguas", "risk": "safe"},
        {"pkg": "com.google.android.play.games", "name": "Google Play Juegos", "risk": "safe"},
        {"pkg": "com.google.android.feedback", "name": "Informes de error de Google", "risk": "safe"},
        {"pkg": "com.google.android.syncadapters.calendar", "name": "Sincronizador de Calendario", "risk": "safe"},
        {"pkg": "com.android.printspooler", "name": "Cola de impresión", "risk": "safe"},
        {"pkg": "com.google.android.marvin.talkback", "name": "TalkBack (solo si no usas lector de pantalla)", "risk": "safe"},
    ],
    "xiaomi": [
        {"pkg": "com.miui.tv.analytics", "name": "Telemetría MIUI TV", "risk": "safe"},
        {"pkg": "com.xiaomi.statistic", "name": "Estadísticas y tracking Xiaomi", "risk": "safe"},
        {"pkg": "com.mitv.tvhome.mitvplus", "name": "Mi TV+ (canales patrocinados)", "risk": "safe"},
        {"pkg": "com.xiaomi.floatingframe", "name": "Marco flotante promocional Xiaomi", "risk": "safe"},
        {"pkg": "com.xm.webcontent", "name": "Contenido web promocional Xiaomi", "risk": "safe"},
        {"pkg": "com.xiaomi.mimusic2", "name": "Mi Music", "risk": "safe"},
        {"pkg": "com.mitv.gallery", "name": "Galería preinstalada Xiaomi", "risk": "safe"},
        {"pkg": "com.xiaomo.tv.milegal", "name": "Aviso legal Mi", "risk": "safe"},
        {"pkg": "fusion.android.tv.demo", "name": "Modo tienda / Demo", "risk": "safe"},
        {"pkg": "android.autoinstalls.config.xiaomi.amelie", "name": "Autoinstalador promocional Xiaomi", "risk": "safe"},
        {"pkg": "com.mstar.android.tv.disclaimercustomization", "name": "Aviso legal MStar", "risk": "safe"},
    ],
    "sony": [
        {"pkg": "com.sony.dtv.demomode", "name": "Modo tienda Sony", "risk": "safe"},
        {"pkg": "com.sony.dtv.osat.album", "name": "Álbum Sony", "risk": "safe"},
        {"pkg": "com.sony.dtv.recommendationservice", "name": "Recomendaciones Sony", "risk": "safe"},
    ],
    "tcl": [
        {"pkg": "com.tcl.partnercustomizer", "name": "Anuncios partner TCL", "risk": "safe"},
        {"pkg": "com.tcl.browser", "name": "Navegador TCL", "risk": "safe"},
        {"pkg": "com.tcl.appcenter", "name": "Tienda secundaria TCL", "risk": "safe"},
    ],
    "philips": [
        {"pkg": "org.droidtv.eum", "name": "Manual electrónico Philips", "risk": "safe"},
        {"pkg": "org.droidtv.demome", "name": "Modo tienda Philips", "risk": "safe"},
    ],
    "hisense": [
        {"pkg": "com.hisense.tv.demo", "name": "Modo tienda Hisense", "risk": "safe"},
    ],
}

KNOWN_APP_NAMES = {
    "com.google.android.youtube.tv": "YouTube",
    "com.netflix.ninja": "Netflix",
    "com.amazon.amazonvideo.livingroom": "Prime Video",
    "com.disney.disneyplus": "Disney+",
    "com.wbd.stream": "Max",
    "com.hbo.hbonow": "HBO / Max",
    "com.hbo.hbomax": "HBO Max",
    "com.apple.atve.androidtv.appletv": "Apple TV",
    "es.rtve.androidtv": "RTVE Play",
    "com.atresplayer.androidtv": "atresplayer",
    "com.mitele.tv": "Mitele",
    "com.movistarplus.androidtv": "Movistar Plus+",
    "com.skyshowtime.skyshowtime.google": "SkyShowtime",
    "com.filmin.androidtv": "Filmin",
    "com.dazn": "DAZN",
    "com.spotify.tv.android": "Spotify",
    "tv.twitch.android.app": "Twitch",
    "org.xbmc.kodi": "Kodi",
    "com.plexapp.android": "Plex",
    "org.jellyfin.androidtv": "Jellyfin",
    "org.videolan.vlc": "VLC",
    "com.stremio.one": "Stremio",
    "com.tivimate.tv": "TiviMate",
    "ar.tvplayer.tv": "TiviMate",
    "com.mediatek.wwtv.tvcenter": "TDT / Live TV",
    "com.optimizer.tvhome": "TV Optimizer",
    "com.ansub.tvhome": "TV Detox (Antiguo)",
    "com.spocky.projengmenu": "Projectivy Launcher",
    "com.google.android.tvlauncher": "Android TV Home (Google)",
    "com.google.android.apps.tv.launcherx": "Google TV Home",
    "com.mitv.tvhome.atv": "Xiaomi PatchWall",
}

KNOWN_LAUNCHERS = [
    ("com.optimizer.tvhome", "com.ansub.tvhome.MainActivity", "TV Optimizer (Recomendado)"),
    ("com.google.android.tvlauncher", ".MainActivity", "Android TV Home (Original Google)"),
    ("com.google.android.apps.tv.launcherx", ".home.HomeActivity", "Google TV Home (Original)"),
    ("com.mitv.tvhome.atv", ".MainActivity", "Xiaomi PatchWall"),
    ("com.spocky.projengmenu", ".ui.home.MainActivity", "Projectivy Launcher"),
    ("com.ansub.tvhome", ".MainActivity", "TV Detox (Base)"),
]


# ---------------------------------------------------------------------------
# ADB Helper Utilities
# ---------------------------------------------------------------------------
def find_adb():
    """Locate official adb executable, preferring modern platform-tools."""
    candidates = []
    local_pt = os.path.join(BASE_DIR, "platform-tools", "adb.exe" if os.name == "nt" else "adb")
    if os.path.isfile(local_pt):
        candidates.append(local_pt)

    which_adb = shutil.which("adb")
    if which_adb:
        candidates.append(which_adb)

    if os.name == "nt":
        local_app = os.environ.get("LOCALAPPDATA", "")
        winget_root = os.path.join(local_app, "Microsoft", "WinGet", "Packages")
        if os.path.isdir(winget_root):
            for entry in os.listdir(winget_root):
                if "PlatformTools" in entry:
                    p = os.path.join(winget_root, entry, "platform-tools", "adb.exe")
                    if os.path.isfile(p):
                        candidates.append(p)
        for extra in [
            r"C:\platform-tools\adb.exe",
            os.path.join(local_app, r"Android\Sdk\platform-tools\adb.exe"),
        ]:
            if os.path.isfile(extra):
                candidates.append(extra)

    for c in candidates:
        if os.path.isfile(c):
            return c
    return "adb"


def normalize_target(raw_ip):
    raw_ip = (raw_ip or "").strip()
    if not raw_ip:
        return ""
    if ":" not in raw_ip:
        return f"{raw_ip}:5555"
    return raw_ip


def get_adb_version(adb_bin):
    try:
        res = subprocess.run([adb_bin, "version"], capture_output=True, text=True, timeout=5)
        out = (res.stdout or "") + (res.stderr or "")
        m = re.search(r"version\s+([\d\.]+)", out)
        return m.group(1) if m else out.splitlines()[0] if out else "desconocida"
    except Exception:
        return "no encontrado"


def run_adb(args, use_target=True, timeout=20, auto_reconnect=True):
    """Run an ADB command safely, enforcing -s <target> and auto-reconnecting on drop."""
    with STATE_LOCK:
        if not STATE["adb_path"]:
            STATE["adb_path"] = find_adb()
            STATE["adb_version"] = get_adb_version(STATE["adb_path"])
        adb_bin = STATE["adb_path"]
        target = STATE["target"]

    cmd = [adb_bin]
    if use_target and target:
        cmd += ["-s", target]
    cmd += args

    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        stdout = (proc.stdout or "").strip()
        stderr = (proc.stderr or "").strip()
        combined = "\n".join([x for x in (stdout, stderr) if x]).strip()
        rc = proc.returncode
    except FileNotFoundError:
        return {
            "ok": False,
            "code": -1,
            "stdout": "",
            "stderr": "ADB no encontrado. Instala Google Platform Tools: winget install Google.PlatformTools",
            "output": "ADB no encontrado. Instala Google Platform Tools: winget install Google.PlatformTools",
            "error_type": "adb_missing",
        }
    except subprocess.TimeoutExpired:
        return {
            "ok": False,
            "code": -2,
            "stdout": "",
            "stderr": f"Tiempo agotado ({timeout}s) esperando respuesta de la TV.",
            "output": f"Tiempo agotado ({timeout}s) esperando respuesta de la TV.",
            "error_type": "timeout",
        }

    low = combined.lower()
    if "unauthorized" in low or "failed to authenticate" in low:
        return {
            "ok": False,
            "code": rc,
            "stdout": stdout,
            "stderr": stderr,
            "output": combined,
            "error_type": "unauthorized",
            "hint": "Acepta el diálogo '¿Permitir depuración USB?' en la pantalla de tu TV (marca 'Permitir siempre').",
        }

    # Auto-reconnect once if TV connection dropped transiently
    if (
        auto_reconnect
        and use_target
        and target
        and rc != 0
        and any(k in low for k in ("device not found", "not found", "device offline", "no devices", "protocol fault"))
    ):
        subprocess.run([adb_bin, "connect", target], capture_output=True, text=True, timeout=8)
        return run_adb(args, use_target=use_target, timeout=timeout, auto_reconnect=False)

    return {
        "ok": rc == 0,
        "code": rc,
        "stdout": stdout,
        "stderr": stderr,
        "output": combined or ("[OK]" if rc == 0 else f"Error ADB (código {rc})"),
        "error_type": "" if rc == 0 else "adb_error",
    }


def is_protected_package(pkg):
    """Return (is_protected, reason) for Hard-Lock enforcement."""
    pkg = (pkg or "").strip()
    if pkg in ALL_HARD_LOCK:
        return True, ALL_HARD_LOCK[pkg]
    # Prefix guards for critical hardware/tuner frameworks
    protected_prefixes = (
        "com.sony.dtv.braviasync",
        "com.jamdeo.tv.",
    )
    for pref in protected_prefixes:
        if pkg.startswith(pref):
            return True, "Servicio crítico del fabricante (protegido por prefijo)"
    return False, ""


def parse_wm_size(output):
    """Parse `adb shell wm size` output and return safe UI dimensions capped at 1920x1080."""
    phys = None
    override = None
    for line in (output or "").splitlines():
        m_ov = re.search(r"Override size:\s*(\d+)x(\d+)", line, re.I)
        if m_ov:
            override = (int(m_ov.group(1)), int(m_ov.group(2)))
        m_ph = re.search(r"Physical size:\s*(\d+)x(\d+)", line, re.I)
        if m_ph:
            phys = (int(m_ph.group(1)), int(m_ph.group(2)))
    raw_w, raw_h = override or phys or (1920, 1080)
    # Ensure landscape for TV
    if raw_h > raw_w:
        raw_w, raw_h = raw_h, raw_w
    # Cap wallpaper max resolution to 1920x1080 (never allocate 4K GPU bitmaps on Android TV UI)
    max_w = min(raw_w, 1920)
    max_h = min(raw_h, 1080)
    return {
        "physical_width": phys[0] if phys else raw_w,
        "physical_height": phys[1] if phys else raw_h,
        "ui_width": raw_w,
        "ui_height": raw_h,
        "max_wallpaper_width": max_w,
        "max_wallpaper_height": max_h,
    }


def detect_brand_profile(manufacturer, brand, model):
    text = f"{manufacturer} {brand} {model}".lower()
    if any(k in text for k in ("xiaomi", "redmi", "mitv", "mi tv")):
        return "xiaomi"
    if "sony" in text or "bravia" in text:
        return "sony"
    if "tcl" in text:
        return "tcl"
    if "philips" in text or "tpv" in text:
        return "philips"
    if "hisense" in text or "toshiba" in text:
        return "hisense"
    return "universal"


def get_device_info():
    props = {}
    for key in (
        "ro.product.manufacturer",
        "ro.product.brand",
        "ro.product.model",
        "ro.build.version.release",
        "ro.build.version.sdk",
    ):
        r = run_adb(["shell", "getprop", key], timeout=8)
        props[key] = r["stdout"].strip() if r["ok"] else ""

    wm = run_adb(["shell", "wm", "size"], timeout=8)
    res_info = parse_wm_size(wm["stdout"] if wm["ok"] else "")

    mem = run_adb(["shell", "cat", "/proc/meminfo"], timeout=8)
    mem_total_mb = 0
    mem_avail_mb = 0
    if mem["ok"]:
        mt = re.search(r"MemTotal:\s+(\d+)\s+kB", mem["stdout"])
        ma = re.search(r"MemAvailable:\s+(\d+)\s+kB", mem["stdout"])
        if mt:
            mem_total_mb = round(int(mt.group(1)) / 1024)
        if ma:
            mem_avail_mb = round(int(ma.group(1)) / 1024)

    home_res = run_adb(
        ["shell", "cmd", "package", "resolve-activity", "--brief", "-c", "android.intent.category.HOME", "-a", "android.intent.action.MAIN"],
        timeout=8,
    )
    active_home = ""
    if home_res["ok"]:
        lines = [ln.strip() for ln in home_res["stdout"].splitlines() if ln.strip()]
        if lines:
            active_home = lines[-1]

    brand_profile = detect_brand_profile(
        props["ro.product.manufacturer"],
        props["ro.product.brand"],
        props["ro.product.model"],
    )

    info = {
        "manufacturer": props["ro.product.manufacturer"] or "Desconocido",
        "brand": props["ro.product.brand"] or "Android TV",
        "model": props["ro.product.model"] or "TV",
        "android_version": props["ro.build.version.release"] or "?",
        "sdk": props["ro.build.version.sdk"] or "?",
        "brand_profile": brand_profile,
        "mem_total_mb": mem_total_mb,
        "mem_avail_mb": mem_avail_mb,
        "active_home": active_home,
        "resolution": res_info,
    }
    with STATE_LOCK:
        STATE["device_info"] = info
    return info


def list_packages_sets():
    """Return (all_installed, disabled_set, user_apps_set)."""
    r_all = run_adb(["shell", "pm", "list", "packages"], timeout=15)
    r_dis = run_adb(["shell", "pm", "list", "packages", "-d"], timeout=15)
    r_usr = run_adb(["shell", "pm", "list", "packages", "-3"], timeout=15)

    def parse_pkgs(text):
        out = set()
        for ln in (text or "").splitlines():
            ln = ln.strip()
            if ln.startswith("package:"):
                out.add(ln.split("package:", 1)[1].strip())
        return out

    return (
        parse_pkgs(r_all["stdout"]) if r_all["ok"] else set(),
        parse_pkgs(r_dis["stdout"]) if r_dis["ok"] else set(),
        parse_pkgs(r_usr["stdout"]) if r_usr["ok"] else set(),
    )


def get_tv_apps():
    """Read real launchable Android TV apps (LEANBACK_LAUNCHER + user apps) installed on the TV."""
    all_pkgs, disabled_pkgs, user_pkgs = list_packages_sets()
    leanback_pkgs = set()

    # Query LEANBACK_LAUNCHER activities
    r_lb = run_adb(
        ["shell", "cmd", "package", "query-activities", "--brief", "-a", "android.intent.action.MAIN", "-c", "android.intent.category.LEANBACK_LAUNCHER"],
        timeout=15,
    )
    if r_lb["ok"]:
        for ln in r_lb["stdout"].splitlines():
            ln = ln.strip()
            if "/" in ln and not ln.startswith("priority") and not ln.startswith("Activity"):
                pkg = ln.split("/", 1)[0].strip()
                if pkg:
                    leanback_pkgs.add(pkg)

    # Combine leanback + user apps, exclude disabled and launcher/internal packages
    excluded = {
        "com.optimizer.tvhome",
        "com.ansub.tvhome",
        "com.google.android.tvlauncher",
        "com.google.android.apps.tv.launcherx",
        "com.android.tv.settings",
    }
    candidates = (leanback_pkgs | user_pkgs) - disabled_pkgs - excluded
    # Ensure Live TV / TDT appears if installed
    if "com.mediatek.wwtv.tvcenter" in all_pkgs and "com.mediatek.wwtv.tvcenter" not in disabled_pkgs:
        candidates.add("com.mediatek.wwtv.tvcenter")

    apps = []
    for pkg in sorted(candidates):
        if pkg not in all_pkgs:
            continue
        friendly = KNOWN_APP_NAMES.get(pkg)
        if not friendly:
            # Derive clean label from package suffix
            parts = [p for p in pkg.split(".") if p not in ("com", "org", "net", "tv", "android", "app", "apps", "google", "livingroom")]
            friendly = " ".join(p.capitalize() for p in parts[-2:]) if parts else pkg
        apps.append({
            "pkg": pkg,
            "name": friendly,
            "is_user": pkg in user_pkgs,
            "is_leanback": pkg in leanback_pkgs,
        })

    # Sort known streaming apps first, then alphabetical
    apps.sort(key=lambda x: (0 if x["pkg"] in KNOWN_APP_NAMES else 1, x["name"].lower()))
    return apps


def get_installed_launchers():
    all_pkgs, disabled_pkgs, _ = list_packages_sets()
    home_res = run_adb(
        ["shell", "cmd", "package", "resolve-activity", "--brief", "-c", "android.intent.category.HOME", "-a", "android.intent.action.MAIN"],
        timeout=8,
    )
    active_home = ""
    if home_res["ok"]:
        lines = [ln.strip() for ln in home_res["stdout"].splitlines() if ln.strip()]
        if lines:
            active_home = lines[-1]

    items = []
    for pkg, act, label in KNOWN_LAUNCHERS:
        installed = pkg in all_pkgs
        disabled = pkg in disabled_pkgs
        is_stock = pkg in HARD_LOCK_LAUNCHERS
        items.append({
            "pkg": pkg,
            "activity": f"{pkg}/{act}",
            "name": label,
            "installed": installed,
            "disabled": disabled,
            "active": active_home.startswith(pkg + "/"),
            "is_stock": is_stock,
        })
    return {"active_home": active_home, "launchers": items}


def build_safe_am_start_cmd(params):
    """Build an adb shell am start command with strict shlex.quote escaping for spaces/accents."""
    parts = [
        "am", "start",
        "-n", "com.optimizer.tvhome/com.ansub.tvhome.MainActivity",
    ]
    for key, val in params.items():
        if val is None:
            continue
        parts += ["--es", str(key), str(val)]
    # Single shell string with POSIX quoting so Android /system/bin/sh preserves spaces & UTF-8
    shell_str = " ".join(shlex.quote(p) for p in parts)
    return ["shell", shell_str]


def get_backups_list():
    files = []
    for fname in sorted(os.listdir(BACKUP_DIR), reverse=True):
        if fname.endswith(".json"):
            fpath = os.path.join(BACKUP_DIR, fname)
            try:
                with open(fpath, "r", encoding="utf-8") as f:
                    meta = json.load(f)
                files.append({
                    "filename": fname,
                    "created_at": meta.get("created_at", ""),
                    "model": meta.get("device", {}).get("model", "TV"),
                    "disabled_count": len(meta.get("disabled_packages", [])),
                    "active_home": meta.get("active_home", ""),
                })
            except Exception:
                pass
    return files


# ---------------------------------------------------------------------------
# HTTP Request Handler
# ---------------------------------------------------------------------------
class StudioHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=BASE_DIR, **kwargs)

    def log_message(self, fmt, *args):
        pass  # Keep console clean

    def send_json(self, payload, status=200):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def read_json(self):
        length = int(self.headers.get("Content-Length", "0"))
        if length <= 0:
            return {}
        raw = self.rfile.read(length)
        return json.loads(raw.decode("utf-8"))

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path

        if path == "/api/ping":
            with STATE_LOCK:
                if not STATE["adb_path"]:
                    STATE["adb_path"] = find_adb()
                    STATE["adb_version"] = get_adb_version(STATE["adb_path"])
                payload = {
                    "ok": True,
                    "version": VERSION,
                    "adb_path": STATE["adb_path"],
                    "adb_version": STATE["adb_version"],
                    "target": STATE["target"],
                    "has_backups": len(get_backups_list()) > 0,
                }
            return self.send_json(payload)

        if path == "/api/device_info":
            if not STATE["target"]:
                return self.send_json({"ok": False, "error": "Conecta primero tu TV."}, 400)
            return self.send_json({"ok": True, "info": get_device_info()})

        if path == "/api/tv_apps":
            if not STATE["target"]:
                return self.send_json({"ok": False, "error": "Conecta primero tu TV."}, 400)
            return self.send_json({"ok": True, "apps": get_tv_apps()})

        if path == "/api/debloat/status":
            if not STATE["target"]:
                return self.send_json({"ok": False, "error": "Conecta primero tu TV."}, 400)
            all_pkgs, disabled_pkgs, _ = list_packages_sets()
            brand_prof = STATE.get("device_info", {}).get("brand_profile", "universal")

            # Build curated profile items filtered to what ACTUALLY exists on the TV
            curated = {}
            for prof_name, entries in DEBLOAT_PROFILES.items():
                curated[prof_name] = []
                for e in entries:
                    pkg = e["pkg"]
                    if pkg in all_pkgs:
                        locked, reason = is_protected_package(pkg)
                        curated[prof_name].append({
                            "pkg": pkg,
                            "name": e["name"],
                            "disabled": pkg in disabled_pkgs,
                            "locked": locked,
                            "lock_reason": reason,
                        })

            # Locked packages actually present on TV (for visibility)
            protected_present = []
            for pkg, reason in sorted(ALL_HARD_LOCK.items()):
                if pkg in all_pkgs:
                    protected_present.append({"pkg": pkg, "reason": reason})

            return self.send_json({
                "ok": True,
                "recommended_profile": brand_prof,
                "profiles": curated,
                "disabled_packages": sorted(disabled_pkgs),
                "protected_present": protected_present,
                "has_backups": len(get_backups_list()) > 0,
            })

        if path == "/api/launchers":
            if not STATE["target"]:
                return self.send_json({"ok": False, "error": "Conecta primero tu TV."}, 400)
            return self.send_json({"ok": True, **get_installed_launchers()})

        if path == "/api/backups":
            return self.send_json({"ok": True, "backups": get_backups_list()})

        if path == "/api/diagnostics/xiaomi":
            if not STATE["target"]:
                return self.send_json({"ok": False, "error": "Conecta primero tu TV."}, 400)
            acc = run_adb(["shell", "settings", "get", "secure", "enabled_accessibility_services"], timeout=8)
            wake = run_adb(["shell", "getprop", "bluetooth.wake_up_rc"], timeout=8)
            home = run_adb(["shell", "cmd", "package", "resolve-activity", "--brief", "-c", "android.intent.category.HOME", "-a", "android.intent.action.MAIN"], timeout=8)
            all_pkgs, dis_pkgs, _ = list_packages_sets()
            critical_checks = {}
            for p in ("com.google.android.tvlauncher", "com.mitv.tvhome.atv", "com.mediatek.wwtv.tvcenter", "com.mediatek.hotkey.dispatcher", "com.mitv.dream"):
                if p in all_pkgs:
                    critical_checks[p] = "DESACTIVADO ⚠️" if p in dis_pkgs else "ACTIVO ✅"
                else:
                    critical_checks[p] = "NO INSTALADO"
            return self.send_json({
                "ok": True,
                "accessibility": acc["stdout"] or "null",
                "wake_up_rc": wake["stdout"] or "(vacío)",
                "active_home": home["stdout"].splitlines()[-1] if home["ok"] and home["stdout"] else "desconocido",
                "critical_packages": critical_checks,
            })

        return super().do_GET()

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path

        try:
            data = self.read_json()
        except Exception as exc:
            return self.send_json({"ok": False, "error": f"JSON inválido: {exc}"}, 400)

        if path == "/api/connect":
            target = normalize_target(data.get("ip", ""))
            if not target:
                return self.send_json({"ok": False, "error": "Introduce la IP de tu televisor."}, 400)

            res = run_adb(["connect", target], use_target=False, timeout=12, auto_reconnect=False)
            dev_check = run_adb(["devices"], use_target=False, timeout=8, auto_reconnect=False)

            status_line = ""
            for ln in dev_check["stdout"].splitlines():
                if target in ln:
                    status_line = ln
                    break

            if "unauthorized" in status_line.lower() or res.get("error_type") == "unauthorized":
                with STATE_LOCK:
                    STATE["target"] = target
                return self.send_json({
                    "ok": False,
                    "error_type": "unauthorized",
                    "error": "TV pendiente de autorización. Acepta '¿Permitir depuración USB?' en la pantalla de tu TV y vuelve a pulsar Conectar.",
                    "output": f"{res['output']}\n{dev_check['output']}",
                })

            if not status_line or "device" not in status_line.split()[-1]:
                return self.send_json({
                    "ok": False,
                    "error": f"No se pudo conectar con {target}. Comprueba que la TV está encendida, en el mismo Wi-Fi y con Depuración USB activa.",
                    "output": f"{res['output']}\n{dev_check['output']}",
                })

            with STATE_LOCK:
                STATE["target"] = target

            info = get_device_info()
            return self.send_json({
                "ok": True,
                "target": target,
                "output": res["output"],
                "info": info,
                "has_backups": len(get_backups_list()) > 0,
            })

        if path == "/api/backup/create":
            if not STATE["target"]:
                return self.send_json({"ok": False, "error": "Conecta primero tu TV."}, 400)
            _, disabled_pkgs, _ = list_packages_sets()
            info = get_device_info()
            ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            safe_model = re.sub(r"[^A-Za-z0-9_-]+", "_", info.get("model", "TV"))
            fname = f"backup_{safe_model}_{ts}.json"
            payload = {
                "version": VERSION,
                "created_at": datetime.datetime.now().isoformat(timespec="seconds"),
                "device": info,
                "active_home": info.get("active_home", ""),
                "disabled_packages": sorted(disabled_pkgs),
            }
            with open(os.path.join(BACKUP_DIR, fname), "w", encoding="utf-8") as f:
                json.dump(payload, f, indent=2, ensure_ascii=False)
            return self.send_json({"ok": True, "filename": fname, "backups": get_backups_list()})

        if path == "/api/backup/restore":
            if not STATE["target"]:
                return self.send_json({"ok": False, "error": "Conecta primero tu TV."}, 400)
            fname = os.path.basename(data.get("filename", ""))
            fpath = os.path.join(BACKUP_DIR, fname)
            if not os.path.isfile(fpath):
                return self.send_json({"ok": False, "error": "Backup no encontrado."}, 404)
            with open(fpath, "r", encoding="utf-8") as f:
                bkp = json.load(f)

            _, current_disabled, _ = list_packages_sets()
            original_disabled = set(bkp.get("disabled_packages", []))
            to_enable = sorted(current_disabled - original_disabled)
            logs = []
            for pkg in to_enable:
                r = run_adb(["shell", "pm", "enable", "--user", "0", pkg], timeout=10)
                logs.append(f"enable {pkg}: {r['output']}")

            # Ensure stock Android TV launcher is restored if it was uninstalled earlier
            run_adb(["shell", "cmd", "package", "install-existing", "com.google.android.tvlauncher"], timeout=10)
            orig_home = bkp.get("active_home", "")
            if orig_home and "/" in orig_home:
                r_h = run_adb(["shell", "cmd", "package", "set-home-activity", orig_home], timeout=10)
                logs.append(f"set-home {orig_home}: {r_h['output']}")

            return self.send_json({"ok": True, "restored_count": len(to_enable), "output": "\n".join(logs) or "Nada que restaurar."})

        if path == "/api/debloat/toggle":
            if not STATE["target"]:
                return self.send_json({"ok": False, "error": "Conecta primero tu TV."}, 400)
            pkg = (data.get("pkg") or "").strip()
            action = data.get("action", "disable")  # "disable" or "enable"
            if not pkg or not re.match(r"^[A-Za-z0-9._-]+$", pkg):
                return self.send_json({"ok": False, "error": "Nombre de paquete inválido."}, 400)

            if action == "disable":
                locked, reason = is_protected_package(pkg)
                if locked:
                    return self.send_json({
                        "ok": False,
                        "blocked": True,
                        "error": f"🔒 BLOQUEADO por Hard-Lock ({pkg}): {reason}",
                    }, 403)
                # ALWAYS reversible disable-user, NEVER pm uninstall
                r = run_adb(["shell", "pm", "disable-user", "--user", "0", pkg], timeout=12)
            else:
                r = run_adb(["shell", "pm", "enable", "--user", "0", pkg], timeout=12)
            return self.send_json({"ok": r["ok"], "pkg": pkg, "action": action, "output": r["output"]})

        if path == "/api/debloat/batch":
            if not STATE["target"]:
                return self.send_json({"ok": False, "error": "Conecta primero tu TV."}, 400)
            packages = data.get("packages", [])
            action = data.get("action", "disable")
            results = []
            blocked = []
            for pkg in packages:
                pkg = (pkg or "").strip()
                if not re.match(r"^[A-Za-z0-9._-]+$", pkg):
                    continue
                if action == "disable":
                    locked, reason = is_protected_package(pkg)
                    if locked:
                        blocked.append({"pkg": pkg, "reason": reason})
                        continue
                    r = run_adb(["shell", "pm", "disable-user", "--user", "0", pkg], timeout=10)
                else:
                    r = run_adb(["shell", "pm", "enable", "--user", "0", pkg], timeout=10)
                results.append({"pkg": pkg, "ok": r["ok"], "output": r["output"]})
            return self.send_json({"ok": True, "results": results, "blocked": blocked})

        if path == "/api/bisect/apply":
            """Binary search isolator: enable `enable_list` and safely disable `disable_list`."""
            if not STATE["target"]:
                return self.send_json({"ok": False, "error": "Conecta primero tu TV."}, 400)
            to_enable = data.get("enable", [])
            to_disable = data.get("disable", [])
            logs = []
            for pkg in to_enable:
                if re.match(r"^[A-Za-z0-9._-]+$", pkg):
                    r = run_adb(["shell", "pm", "enable", "--user", "0", pkg], timeout=10)
                    logs.append(f"[ON ] {pkg}: {r['output']}")
            for pkg in to_disable:
                if re.match(r"^[A-Za-z0-9._-]+$", pkg):
                    locked, reason = is_protected_package(pkg)
                    if locked:
                        logs.append(f"[🔒 ] {pkg}: omitido ({reason})")
                        continue
                    r = run_adb(["shell", "pm", "disable-user", "--user", "0", pkg], timeout=10)
                    logs.append(f"[OFF] {pkg}: {r['output']}")
            return self.send_json({"ok": True, "output": "\n".join(logs)})

        if path == "/api/launchers/set":
            if not STATE["target"]:
                return self.send_json({"ok": False, "error": "Conecta primero tu TV."}, 400)
            activity = (data.get("activity") or "").strip()
            if "/" not in activity:
                return self.send_json({"ok": False, "error": "Actividad de launcher inválida."}, 400)
            pkg = activity.split("/", 1)[0]
            # Make sure target launcher is installed & enabled first
            run_adb(["shell", "cmd", "package", "install-existing", pkg], timeout=10)
            run_adb(["shell", "pm", "enable", "--user", "0", pkg], timeout=10)
            r = run_adb(["shell", "cmd", "package", "set-home-activity", activity], timeout=10)
            return self.send_json({"ok": r["ok"], "output": r["output"], **get_installed_launchers()})

        if path == "/api/launchers/restore_stock":
            if not STATE["target"]:
                return self.send_json({"ok": False, "error": "Conecta primero tu TV."}, 400)
            logs = []
            # Try Android TV launcher first, then Google TV launcherx
            r1 = run_adb(["shell", "cmd", "package", "install-existing", "com.google.android.tvlauncher"], timeout=10)
            logs.append(f"install-existing tvlauncher: {r1['output']}")
            r2 = run_adb(["shell", "pm", "enable", "--user", "0", "com.google.android.tvlauncher"], timeout=10)
            logs.append(f"enable tvlauncher: {r2['output']}")
            r3 = run_adb(["shell", "cmd", "package", "set-home-activity", "com.google.android.tvlauncher/.MainActivity"], timeout=10)
            logs.append(f"set-home tvlauncher: {r3['output']}")
            if not r3["ok"]:
                r4 = run_adb(["shell", "pm", "enable", "--user", "0", "com.google.android.apps.tv.launcherx"], timeout=10)
                r5 = run_adb(["shell", "cmd", "package", "set-home-activity", "com.google.android.apps.tv.launcherx/.home.HomeActivity"], timeout=10)
                logs.append(f"fallback launcherx: {r4['output']} / {r5['output']}")
            return self.send_json({"ok": True, "output": "\n".join(logs), **get_installed_launchers()})

        if path == "/api/wallpaper/upload":
            if not STATE["target"]:
                return self.send_json({"ok": False, "error": "Conecta primero tu TV."}, 400)
            b64_img = data.get("image_base64", "")
            width = int(data.get("width", 0))
            height = int(data.get("height", 0))

            # Enforce strict resolution cap against TV UI size
            res_info = STATE.get("device_info", {}).get("resolution", {})
            max_w = int(res_info.get("max_wallpaper_width", 1920))
            max_h = int(res_info.get("max_wallpaper_height", 1080))
            if width > max_w or height > max_h:
                return self.send_json({
                    "ok": False,
                    "error": f"Resolución rechazada ({width}x{height}): supera el máximo del televisor ({max_w}x{max_h}).",
                }, 400)

            if "," in b64_img:
                b64_img = b64_img.split(",", 1)[1]
            raw_bytes = base64.b64decode(b64_img)
            if len(raw_bytes) > 2 * 1024 * 1024:
                return self.send_json({"ok": False, "error": "Imagen demasiado pesada (> 2 MB). Usa calidad JPEG o modo Eco 720p."}, 400)

            tmp_path = os.path.join(DATA_DIR, "wallpaper_upload.jpg")
            with open(tmp_path, "wb") as f:
                f.write(raw_bytes)

            remote_path = "/sdcard/Download/optimizer_bg.jpg"
            r_push = run_adb(["push", tmp_path, remote_path], timeout=25)
            r_grant = run_adb(["shell", "pm", "grant", "com.optimizer.tvhome", "android.permission.READ_EXTERNAL_STORAGE"], timeout=10)
            return self.send_json({
                "ok": r_push["ok"],
                "remote_path": remote_path,
                "size_kb": round(len(raw_bytes) / 1024, 1),
                "gpu_mb": round((width * height * 4) / (1024 * 1024), 2) if width and height else 0,
                "output": f"push: {r_push['output']}\ngrant: {r_grant['output']}",
            })

        if path == "/api/optimizer/apply":
            if not STATE["target"]:
                return self.send_json({"ok": False, "error": "Conecta primero tu TV."}, 400)
            params = {
                "gradient": str(data.get("gradient", "0")),
                "subtitle": str(data.get("subtitle", "")),
                "autotv": "1" if data.get("autotv") else "0",
                "clock": "1" if data.get("clock", True) else "0",
                "apps": ",".join(data.get("apps", [])),
            }
            if data.get("wallpaper_path"):
                params["wallpaper"] = str(data["wallpaper_path"])
            cmd = build_safe_am_start_cmd(params)
            r = run_adb(cmd, timeout=15)
            return self.send_json({"ok": r["ok"], "cmd": "adb " + " ".join(cmd), "output": r["output"]})

        if path == "/api/apk/install":
            if not STATE["target"]:
                return self.send_json({"ok": False, "error": "Conecta primero tu TV."}, 400)
            b64_apk = data.get("apk_base64", "")
            filename = os.path.basename(data.get("filename", "optimizer.apk"))
            pkg_hint = data.get("package_name", "com.optimizer.tvhome")
            if "," in b64_apk:
                b64_apk = b64_apk.split(",", 1)[1]
            raw_apk = base64.b64decode(b64_apk)
            tmp_apk = os.path.join(tempfile.gettempdir(), f"tvopt_{filename}")
            with open(tmp_apk, "wb") as f:
                f.write(raw_apk)

            logs = []
            r_inst = run_adb(["install", "-r", tmp_apk], timeout=60)
            logs.append(f"install -r: {r_inst['output']}")

            # Automatic recovery for INSTALL_FAILED_UPDATE_INCOMPATIBLE
            if not r_inst["ok"] and "INSTALL_FAILED_UPDATE_INCOMPATIBLE" in r_inst["output"]:
                logs.append("⚠ Firma distinta detectada: desinstalando versión previa automáticamente...")
                r_un = run_adb(["uninstall", pkg_hint], timeout=20)
                logs.append(f"uninstall {pkg_hint}: {r_un['output']}")
                r_inst = run_adb(["install", tmp_apk], timeout=60)
                logs.append(f"reinstall: {r_inst['output']}")

            if r_inst["ok"]:
                r_gr = run_adb(["shell", "pm", "grant", pkg_hint, "android.permission.READ_EXTERNAL_STORAGE"], timeout=10)
                logs.append(f"grant READ_EXTERNAL_STORAGE: {r_gr['output']}")

            try:
                os.remove(tmp_apk)
            except Exception:
                pass

            return self.send_json({"ok": r_inst["ok"], "output": "\n".join(logs)})

        if path == "/api/adb/exec":
            raw_cmd = (data.get("cmd") or "").strip()
            if not raw_cmd:
                return self.send_json({"ok": False, "error": "Comando vacío."}, 400)
            if raw_cmd.lower().startswith("adb "):
                raw_cmd = raw_cmd[4:].strip()

            # Safety guard: warn if user accidentally pasted two `shell` commands on one line
            if raw_cmd.count("shell ") > 1:
                return self.send_json({
                    "ok": False,
                    "output": "⚠ Has pegado varios comandos 'shell' en la misma línea. Envíalos de uno en uno.",
                })

            # Hard-lock guard even in terminal for accidental `pm uninstall` on locked packages
            low_cmd = raw_cmd.lower()
            if "pm uninstall" in low_cmd:
                for locked_pkg, reason in ALL_HARD_LOCK.items():
                    if locked_pkg in raw_cmd:
                        return self.send_json({
                            "ok": False,
                            "output": f"🔒 BLOQUEADO por seguridad: nunca uses 'pm uninstall' en {locked_pkg} ({reason}).",
                        })

            parts = shlex.split(raw_cmd)
            no_target_cmds = {"connect", "disconnect", "devices", "version", "kill-server", "start-server", "pair"}
            use_target = bool(parts and parts[0] not in no_target_cmds)
            r = run_adb(parts, use_target=use_target, timeout=25)
            return self.send_json({"ok": r["ok"], "output": r["output"], "error_type": r.get("error_type", "")})

        return self.send_json({"ok": False, "error": f"Unknown endpoint: {path}"}, 404)


def main():
    STATE["adb_path"] = find_adb()
    STATE["adb_version"] = get_adb_version(STATE["adb_path"])
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer((HOST, PORT), StudioHandler) as httpd:
        print(f"==================================================")
        print(f" TV Optimizer Studio v{VERSION} (Blindado)")
        print(f" URL: http://{HOST}:{PORT}")
        print(f" ADB: {STATE['adb_path']} (v{STATE['adb_version']})")
        print(f"==================================================")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nServidor detenido.")


if __name__ == "__main__":
    main()
