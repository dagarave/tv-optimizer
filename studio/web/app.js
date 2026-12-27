
const I18N = {
  es: {
    nav_connect: "Conexión y Backup", nav_studio: "Personalizar Optimizer", nav_launchers: "Launchers",
    nav_debloat: "Debloat y Paquetes", nav_ram: "Servicios y RAM", nav_apk: "Instalar APKs", nav_help: "Ayuda y Aviso Legal",
    bridge_checking: "Comprobando puente...", bridge_on: "Puente Python activo", bridge_off: "Puente desconectado",
    connect_title: "Conexión ADB y Copia de Seguridad", connect_sub: "Compatible con cualquier Android TV / Google TV. Conecta tu televisor y guarda un backup antes de hacer cambios.",
    lbl_ip: "IP y puerto de la TV", lbl_adb: "Ruta de adb.exe (o simplemente 'adb')",
    btn_connect: "Conectar a la TV", btn_devices: "Ver dispositivos", btn_grant: "Dar permiso de fondo a Optimizer",
    btn_reboot: "Reiniciar TV", btn_save_cfg: "Guardar configuración",
    backup_title: "🛡️ Copia de Seguridad y Restauración (Recomendado antes de empezar)",
    backup_sub: "Guarda el estado exacto de tus aplicaciones y launcher original en studio/data/backups/ (privado, nunca se sube a GitHub).",
    btn_create_backup: "💾 Crear Backup de la TV ahora", btn_refresh_backups: "🔄 Actualizar lista", btn_restore: "↩️ Restaurar",
    studio_title: "Personalizar Optimizer en Vivo", studio_sub: "Arrastra las apps para reordenarlas, mueve el reloj, recorta tu foto a 16:9 optimizada o elige un degradado integrado.",
    lbl_wp_photo: "1. Foto de fondo propia (recorte automático 16:9 optimizado)", btn_apply_all: "✨ Aplicar todo en la TV ahora", btn_sync_apps: "🔄 Sincronizar apps reales de la TV", empty_apps_hint: "Conecta tu TV y pulsa Sincronizar para ver tus apps reales",
    lbl_res: "Resolución de salida", lbl_zoom: "Zoom", lbl_pos_x: "Encuadre horizontal (X)", lbl_pos_y: "Encuadre vertical (Y)",
    lbl_dim: "Oscurecimiento sobre foto propia", lbl_subtitle: "Texto de bienvenida (debajo del reloj)",
    lbl_presets: "O elige un degradado integrado de Optimizer (0 MB extra de imagen)",
    lbl_clock: "Formato reloj", lbl_clockpos: "Posición reloj", pos_left: "Izquierda", pos_center: "Centro", pos_right: "Derecha",
    lbl_autotv: "Autoarranque TDT", opt_off: "Desactivado", opt_on: "Activado", lbl_quick: "Atajos arriba a la derecha",
    launchers_title: "Selector de Launchers", launchers_sub: "Cambia en un clic entre Optimizer, TV-Detox, Projectivy o el launcher original de Google TV.",
    l_opt_desc: "Fork ultraligero con foto propia, posición de reloj, subtítulo y autoarranque TDT.",
    l_detox_desc: "Versión original minimalista de 52 KB.", l_proj_desc: "Launcher avanzado de Play Store con filas y personalización completa.",
    l_gtv_desc: "Launcher de fábrica (puedes desactivarlo o restaurarlo en cualquier momento).",
    btn_open: "Abrir", btn_sethome: "Fijar como Inicio", btn_disable_gtv: "Desactivar", btn_restore_gtv: "Restaurar",
    debloat_title: "Debloat Seguro y Gestor de Paquetes", debloat_sub: "Elige el perfil de tu televisor (Universal para cualquier Android TV, o específico de Xiaomi). Los paquetes críticos están bloqueados.",
    lbl_profile: "Perfil de televisor",
    btn_load_pkgs: "🔄 Cargar estado real desde la TV", btn_prof_safe: "🧹 Aplicar Limpieza Segura",
    btn_prof_max: "⚡ Limpieza Máxima (+ Katniss)", btn_restore_all: "↩️ Restaurar todos los seguros",
    ram_title: "Monitor de Servicios y RAM (Bajo Demanda)", ram_sub: "Pulsa el botón para consultar la memoria real (PSS) de tu TV sin sobrecargarla en segundo plano.",
    btn_analyze_ram: "📊 Analizar Servicios y RAM ahora", ram_top_title: "Principales procesos en memoria (PSS)",
    ram_empty: "Pulsa 'Analizar Servicios y RAM ahora' para cargar los datos.",
    apk_title: "Instalador de Aplicaciones (.apk)", apk_sub: "Arrastra aquí tu archivo optimizer.apk o cualquier app de Android TV para instalarla directamente.",
    apk_drop_text: "Arrastra un archivo .apk aquí o haz clic para seleccionarlo",
    help_title: "Guía de Ayuda y Aviso de Responsabilidad", help_sub: "Lee atentamente antes de modificar paquetes del sistema en tu televisor.",
    disclaimer_text: "⚠️ AVISO DE RESPONSABILIDAD: Esta herramienta se ofrece 'tal cual' con fines educativos y de optimización personal. Aunque incluye bloqueos de seguridad y copia de seguridad, cada usuario utiliza ADB y modifica su televisor bajo su propia responsabilidad. Haz siempre un Backup antes de empezar.",
    h1_q: "1. ¿Cómo activo la Depuración ADB en mi Android TV?",
    h1_a: "Ve a Ajustes > Preferencias del dispositivo > Información > pulsa 7 veces en 'Compilación'. Después entra en Opciones de desarrollador y activa 'Depuración USB' y 'Depuración de red'. Desactívala cuando termines.",
    h2_q: "2. ¿Cómo hago un Backup y cómo lo restauro si algo va mal?",
    h2_a: "En la pestaña 'Conexión y Backup', pulsa 'Crear Backup de la TV ahora'. Esto guarda la lista de tus apps activas y tu launcher original. Si alguna vez quieres volver atrás, pulsa 'Restaurar' en ese backup.",
    h3_q: "3. ¿Por qué no se sube mi foto de fondo a GitHub?",
    h3_a: "Tu foto se optimiza en tu navegador, se guarda solo en studio/data/wallpapers/ y se envía por Wi-Fi a tu TV. El archivo .gitignore bloquea esa carpeta, tus backups y tu IP.",
    term_title: "Terminal ADB en Vivo", btn_copy: "Copiar", btn_clear: "Limpiar",
    btn_disable: "Desactivar", btn_enable: "Activar", locked: "🔒 Bloqueado",
    modal_add_title: "Añadir aplicación a la barra de Optimizer", btn_fetch_apps: "🔄 Leer apps instaladas en la TV",
    btn_add_manual: "+ Añadir manualmente", btn_close: "Cerrar"
  },
  en: {
    nav_connect: "Connection & Backup", nav_studio: "Customize Optimizer", nav_launchers: "Launchers",
    nav_debloat: "Debloat & Packages", nav_ram: "Services & RAM", nav_apk: "Install APKs", nav_help: "Help & Disclaimer",
    bridge_checking: "Checking bridge...", bridge_on: "Python bridge online", bridge_off: "Bridge offline",
    connect_title: "ADB Connection & Backup", connect_sub: "Works with any Android TV / Google TV. Connect your TV and create a restore point before making changes.",
    lbl_ip: "TV IP & Port", lbl_adb: "Path to adb.exe (or just 'adb')",
    btn_connect: "Connect to TV", btn_devices: "List devices", btn_grant: "Grant Wallpaper Permission",
    btn_reboot: "Reboot TV", btn_save_cfg: "Save configuration",
    backup_title: "🛡️ Backup & Restore (Recommended before starting)",
    backup_sub: "Saves your exact enabled/disabled apps and stock launcher to studio/data/backups/ (private, never pushed to GitHub).",
    btn_create_backup: "💾 Create TV Backup now", btn_refresh_backups: "🔄 Refresh list", btn_restore: "↩️ Restore",
    studio_title: "Customize Optimizer Live", studio_sub: "Drag tiles to reorder, move the clock, crop your photo to optimized 16:9, or pick a built-in gradient.",
    lbl_wp_photo: "1. Custom background photo (auto 16:9 optimized crop)", btn_apply_all: "✨ Apply everything to TV now", btn_sync_apps: "🔄 Sync real TV apps", empty_apps_hint: "Connect your TV and click Sync to load real apps",
    lbl_res: "Output resolution", lbl_zoom: "Zoom", lbl_pos_x: "Horizontal pan (X)", lbl_pos_y: "Vertical pan (Y)",
    lbl_dim: "Dark overlay over custom photo", lbl_subtitle: "Welcome subtitle (under clock)",
    lbl_presets: "Or pick a built-in Optimizer gradient (0 MB extra image)",
    lbl_clock: "Clock format", lbl_clockpos: "Clock position", pos_left: "Left", pos_center: "Center", pos_right: "Right",
    lbl_autotv: "Auto-boot Live TV", opt_off: "Disabled", opt_on: "Enabled", lbl_quick: "Top-right shortcuts",
    launchers_title: "Launcher Switcher", launchers_sub: "Switch in one click between Optimizer, TV-Detox, Projectivy, or stock Google TV.",
    l_opt_desc: "Ultra-light fork with custom wallpaper, clock position, subtitle, and Live TV auto-boot.",
    l_detox_desc: "Original 52 KB minimalist launcher.", l_proj_desc: "Advanced Play Store launcher with custom rows.",
    l_gtv_desc: "Stock factory launcher (disable or restore anytime).",
    btn_open: "Open", btn_sethome: "Set as Default Home", btn_disable_gtv: "Disable", btn_restore_gtv: "Restore",
    debloat_title: "Safe Debloat & Package Manager", debloat_sub: "Select your TV profile (Universal for any Android TV, or Xiaomi-specific). Critical packages are locked.",
    lbl_profile: "TV Profile",
    btn_load_pkgs: "🔄 Load real state from TV", btn_prof_safe: "🧹 Apply Safe Cleanup",
    btn_prof_max: "⚡ Max Cleanup (+ Katniss)", btn_restore_all: "↩️ Restore all safe packages",
    ram_title: "Services & RAM Monitor (On Demand)", ram_sub: "Click to inspect real PSS memory usage without polling in the background.",
    btn_analyze_ram: "📊 Analyze Services & RAM now", ram_top_title: "Top Processes in Memory (PSS)",
    ram_empty: "Click 'Analyze Services & RAM now' to load data.",
    apk_title: "APK App Installer", apk_sub: "Drag & drop optimizer.apk or any Android TV app here to install directly.",
    apk_drop_text: "Drag & drop an .apk file here or click to browse",
    help_title: "Quick Help & Disclaimer", help_sub: "Read carefully before modifying system packages on your TV.",
    disclaimer_text: "⚠️ DISCLAIMER: This tool is provided 'as is' for educational and personal optimization purposes. While it includes safety locks and backup/restore, you use ADB and modify your TV strictly at your own risk. Always create a Backup first.",
    h1_q: "1. How do I enable ADB Debugging on my Android TV?",
    h1_a: "Go to Settings > Device Preferences > About > click 'Build' 7 times. Then open Developer Options and enable 'USB debugging' and 'Network debugging'. Turn it off when finished.",
    h2_q: "2. How do I Backup and Restore if something goes wrong?",
    h2_a: "In the 'Connection & Backup' tab, click 'Create TV Backup now'. It saves your active packages and original launcher. Click 'Restore' anytime to revert.",
    h3_q: "3. Is my personal background photo uploaded to GitHub?",
    h3_a: "Never. Your photo is optimized in your browser, stored locally in studio/data/wallpapers/, and pushed over Wi-Fi to your TV. .gitignore blocks wallpapers, backups, and your IP.",
    term_title: "Live ADB Terminal", btn_copy: "Copy", btn_clear: "Clear",
    btn_disable: "Disable", btn_enable: "Enable", locked: "🔒 Locked",
    modal_add_title: "Add app to Optimizer bar", btn_fetch_apps: "🔄 Read installed apps from TV",
    btn_add_manual: "+ Add manually", btn_close: "Close"
  }
};

// Exact visual match to Optimizer's 14 built-in gradients + Custom
const PRESETS = [
  { name: "Custom", dot: "#38bdf8", css: "linear-gradient(135deg,#38bdf8,#818cf8,#f472b6)" },
  { name: "Dusk", dot: "#ff8048", css: "radial-gradient(circle at 8% -10%, rgba(255,128,72,0.38), transparent 65%), radial-gradient(circle at 100% 110%, rgba(170,60,140,0.32), transparent 55%), linear-gradient(180deg,#15100f,#0a0809,#050405)" },
  { name: "Midnight", dot: "#4a6cff", css: "radial-gradient(circle at 8% -10%, rgba(74,108,255,0.40), transparent 65%), radial-gradient(circle at 100% 110%, rgba(90,60,200,0.32), transparent 55%), linear-gradient(180deg,#0e1220,#080a13,#040509)" },
  { name: "Plum", dot: "#c050b4", css: "radial-gradient(circle at 8% -10%, rgba(192,80,180,0.40), transparent 65%), radial-gradient(circle at 100% 110%, rgba(100,64,210,0.32), transparent 55%), linear-gradient(180deg,#170e19,#0c070d,#050306)" },
  { name: "Forest", dot: "#50b478", css: "radial-gradient(circle at 8% -10%, rgba(80,180,120,0.36), transparent 65%), radial-gradient(circle at 100% 110%, rgba(40,150,130,0.30), transparent 55%), linear-gradient(180deg,#0c150f,#070c09,#030604)" },
  { name: "Graphite", dot: "#94a3b8", css: "radial-gradient(circle at 8% -10%, rgba(255,255,255,0.22), transparent 65%), radial-gradient(circle at 100% 110%, rgba(160,180,200,0.18), transparent 55%), linear-gradient(180deg,#151617,#0b0c0d,#050506)" },
  { name: "Ocean", dot: "#26b4c8", css: "radial-gradient(circle at 8% -10%, rgba(38,180,200,0.38), transparent 65%), radial-gradient(circle at 100% 110%, rgba(42,100,192,0.32), transparent 55%), linear-gradient(180deg,#0a1517,#060c0e,#030607)" },
  { name: "Ember", dot: "#ff5a24", css: "radial-gradient(circle at 8% -10%, rgba(255,90,36,0.42), transparent 65%), radial-gradient(circle at 100% 110%, rgba(200,40,60,0.34), transparent 55%), linear-gradient(180deg,#190d08,#0d0605,#060303)" },
  { name: "Sunset", dot: "#ff8a4c", css: "radial-gradient(circle at 8% -10%, rgba(255,138,76,0.65), transparent 65%), radial-gradient(circle at 100% 110%, rgba(224,69,122,0.55), transparent 55%), linear-gradient(180deg,#8c3a5e,#5e2348,#22101e)" },
  { name: "Lagoon", dot: "#30c8e0", css: "radial-gradient(circle at 8% -10%, rgba(48,200,224,0.60), transparent 65%), radial-gradient(circle at 100% 110%, rgba(122,76,224,0.52), transparent 55%), linear-gradient(180deg,#14588e,#15366e,#0a1632)" },
  { name: "Aurora", dot: "#38e0a0", css: "radial-gradient(circle at 8% -10%, rgba(56,224,160,0.60), transparent 65%), radial-gradient(circle at 100% 110%, rgba(160,80,240,0.58), transparent 55%), linear-gradient(180deg,#0f4048,#0f2e3a,#08141c)" },
  { name: "Coral", dot: "#ffb070", css: "radial-gradient(circle at 8% -10%, rgba(255,176,112,0.60), transparent 65%), radial-gradient(circle at 100% 110%, rgba(224,64,144,0.48), transparent 55%), linear-gradient(180deg,#c0604e,#8a3456,#2e1230)" },
  { name: "Iris", dot: "#c080ff", css: "radial-gradient(circle at 8% -10%, rgba(192,128,255,0.60), transparent 65%), radial-gradient(circle at 100% 110%, rgba(74,124,255,0.52), transparent 55%), linear-gradient(180deg,#5a3cae,#3a2a84,#16123a)" },
  { name: "Meadow", dot: "#a8e070", css: "radial-gradient(circle at 8% -10%, rgba(168,224,112,0.60), transparent 65%), radial-gradient(circle at 100% 110%, rgba(48,168,168,0.45), transparent 55%), linear-gradient(180deg,#2e6e4c,#1c4a40,#0a201e)" },
  { name: "Gold", dot: "#ffd060", css: "radial-gradient(circle at 8% -10%, rgba(255,208,96,0.60), transparent 65%), radial-gradient(circle at 100% 110%, rgba(255,80,64,0.48), transparent 55%), linear-gradient(180deg,#b07624,#86401e,#2a1410)" }
];

const COMMON_TV_APPS = [
  { pkg: "com.google.android.youtube.tv", label: "YouTube" },
  { pkg: "com.netflix.ninja", label: "Netflix" },
  { pkg: "com.amazon.amazonvideo.livingroom", label: "Prime Video" },
  { pkg: "com.disney.disneyplus", label: "Disney+" },
  { pkg: "com.wbd.stream", label: "Max" },
  { pkg: "com.plexapp.android", label: "Plex" },
  { pkg: "org.xbmc.kodi", label: "Kodi" },
  { pkg: "com.spotify.tv.android", label: "Spotify" },
  { pkg: "com.movistarplus.androidtv", label: "Movistar+" },
  { pkg: "es.rtve.rtveplay.tv", label: "RTVE Play" },
  { pkg: "com.atresplayer.tv", label: "Atresplayer" },
  { pkg: "com.mediatek.wwtv.tvcenter", label: "TV / TDT" }
];

let state = {
  lang: "es",
  selectedWp: "Dusk",
  rawImage: null,
  optimizedDataUrl: null,
  optimizedKB: 0,
  apps: [],
  installedTvApps: [],
  dragIndex: null,
  allProfiles: [],
  profilePackages: [],
  disabledSet: new Set()
};

const $ = (id) => document.getElementById(id);

function logTerm(msg) {
  const el = $("termOut");
  el.textContent += "\n" + msg;
  el.scrollTop = el.scrollHeight;
}

function updateLiveClock() {
  const now = new Date();
  const mode = $("clockSelect").value;
  const use12 = mode === "12";
  const locale = state.lang === "es" ? "es-ES" : "en-US";
  $("prevDate").textContent = now.toLocaleDateString(locale, { weekday: "long", day: "numeric", month: "long" });
  $("prevClock").textContent = now.toLocaleTimeString(locale, { hour: "2-digit", minute: "2-digit", hour12: use12 });
}

function applyLang(lang) {
  state.lang = lang;
  document.querySelectorAll(".lang-btn").forEach(b => b.classList.toggle("active", b.dataset.lang === lang));
  const dict = I18N[lang];
  document.querySelectorAll("[data-i18n]").forEach(el => {
    const k = el.dataset.i18n;
    if (dict[k]) el.textContent = dict[k];
  });
  renderPackages();
  updateRamEstimate();
  updateLiveClock();
}

async function api(path, body = null) {
  const opts = body ? { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) } : {};
  const res = await fetch(path, opts);
  return res.json();
}

async function runAdbCmd(args, raw = null) {
  const adb_path = $("adbPath").value.trim() || "adb";
  logTerm(`$ adb ${raw ? raw : args.join(" ")}`);
  try {
    const res = await api("/api/adb", raw ? { raw, adb_path } : { args, adb_path });
    logTerm(res.output || (res.ok ? "[OK]" : "[ERROR]"));
    return res;
  } catch (e) {
    logTerm(`[Bridge Error] ${e.message}`);
    return { ok: false, output: e.message };
  }
}

window.launchApp = (comp) => runAdbCmd(["shell", "am", "start", "-n", comp]);
window.launchPkg = (pkg) => runAdbCmd(["shell", "monkey", "-p", pkg, "-c", "android.intent.category.LEANBACK_LAUNCHER", "1"]);
window.setHome = (comp) => runAdbCmd(["shell", "cmd", "package", "set-home-activity", comp]);

function selectProfileById(id) {
  const found = state.allProfiles.find(p => p.id === id) || state.allProfiles[0];
  if (!found) return;
  $("profileSelect").value = found.id;
  state.profilePackages = found.packages || [];
  renderPackages();
  updateRamEstimate();
}

async function detectTvAndSelectProfile() {
  const adb_path = $("adbPath").value.trim() || "adb";
  try {
    const info = await api("/api/device_info", { adb_path });
    if (info.ok && info.model) {
      $("deviceInfoText").textContent = `${info.brand} ${info.model} (Android ${info.android})`;
      $("deviceBadge").classList.add("show");
      const hay = `${info.brand} ${info.model}`.toLowerCase();
      const matched = state.allProfiles.find(p => (p.match_brands || []).some(b => hay.includes(b)));
      selectProfileById(matched ? matched.id : "generic-android-tv");
    }
  } catch (e) {}
}

async function syncTvApps(overwrite = true) {
  const adb_path = $("adbPath").value.trim() || "adb";
  logTerm("Reading real installed TV apps via ADB ...");
  try {
    const res = await api("/api/tv_apps", { adb_path });
    logTerm(res.output || (res.ok ? "[OK]" : "[ERROR]"));
    if (res.ok && Array.isArray(res.apps)) {
      state.installedTvApps = res.apps;
      if (overwrite || state.apps.length === 0) {
        state.apps = res.apps.slice(0, 6);
        renderTiles();
        updateRamEstimate();
        api("/api/config", { apps: state.apps }).catch(() => {});
      }
    }
    return res;
  } catch (e) {
    logTerm(`[Sync Error] ${e.message}`);
    return { ok: false, apps: [] };
  }
}


function updateRamEstimate() {
  const baseMb = 12.0;
  let wpMb = 0;
  if (state.selectedWp === "Custom") {
    wpMb = $("cropRes").value === "1280x720" ? 3.5 : 8.0;
  }
  const tilesMb = state.apps.length * 0.4;
  const quicksMb = document.querySelectorAll(".q-chk:checked").length * 0.2;
  const subMb = $("subtitleInput").value.trim() ? 0.2 : 0;
  const totalMb = (baseMb + wpMb + tilesMb + quicksMb + subMb).toFixed(1);
  const savedVsGoogle = Math.max(0, Math.round(210 - parseFloat(totalMb)));

  if (state.lang === "es") {
    $("ramEstText").innerHTML = `🧠 RAM estimada de Optimizer: <strong>~${totalMb} MB</strong> (Base 12 MB + Fondo ${wpMb} MB + ${state.apps.length} apps)`;
    $("ramEstSaved").textContent = `Ahorro vs Google TV (~210 MB): ~${savedVsGoogle} MB libres`;
  } else {
    $("ramEstText").innerHTML = `🧠 Estimated Optimizer RAM: <strong>~${totalMb} MB</strong> (Base 12 MB + Wallpaper ${wpMb} MB + ${state.apps.length} apps)`;
    $("ramEstSaved").textContent = `Saved vs Stock Google TV (~210 MB): ~${savedVsGoogle} MB free`;
  }

  let freedDebloat = 0;
  state.profilePackages.forEach(p => {
    if (state.disabledSet.has(p.pkg)) freedDebloat += (p.ram_mb || 0);
  });
  $("debloatRamText").innerHTML = state.lang === "es"
    ? `🧹 RAM estimada liberada por paquetes desactivados: <strong>~${freedDebloat} MB</strong>`
    : `🧹 Estimated RAM freed by disabled packages: <strong>~${freedDebloat} MB</strong>`;
}

function processCrop() {
  if (!state.rawImage) return;
  const [tw, th] = $("cropRes").value.split("x").map(Number);
  const zoom = Number($("cropZoom").value) / 100;
  const px = Number($("cropX").value) / 100;
  const py = Number($("cropY").value) / 100;
  $("zoomVal").textContent = Math.round(zoom * 100) + "%";

  const canvas = document.createElement("canvas");
  canvas.width = tw;
  canvas.height = th;
  const ctx = canvas.getContext("2d");

  const img = state.rawImage;
  const baseScale = Math.max(tw / img.width, th / img.height);
  const drawW = img.width * baseScale * zoom;
  const drawH = img.height * baseScale * zoom;
  const offsetX = (tw - drawW) * px;
  const offsetY = (th - drawH) * py;

  ctx.fillStyle = "#000";
  ctx.fillRect(0, 0, tw, th);
  ctx.drawImage(img, offsetX, offsetY, drawW, drawH);

  const dataUrl = canvas.toDataURL("image/jpeg", 0.86);
  state.optimizedDataUrl = dataUrl;
  state.optimizedKB = Math.round((dataUrl.length * 3) / 4 / 1024);
  $("cropMeta").textContent = `OK: ${tw}×${th} (16:9) · ~${state.optimizedKB} KB`;
  updatePreview();
}

function renderTiles() {
  const box = $("tvTiles");
  box.innerHTML = "";
  if (state.apps.length === 0) {
    const hint = document.createElement("div");
    hint.className = "tv-tile";
    hint.style.gridColumn = "span 5";
    hint.style.cursor = "pointer";
    hint.style.fontWeight = "400";
    hint.style.opacity = "0.85";
    hint.textContent = I18N[state.lang].empty_apps_hint || "Conecta tu TV para cargar tus apps reales";
    hint.onclick = () => syncTvApps(true);
    box.appendChild(hint);
  }
  state.apps.forEach((app, idx) => {
    const el = document.createElement("div");
    el.className = "tv-tile";
    el.draggable = true;
    el.innerHTML = `<span>${app.label}</span><button class="tile-del" title="Remove">×</button>`;

    el.querySelector(".tile-del").onclick = (e) => {
      e.stopPropagation();
      state.apps.splice(idx, 1);
      renderTiles();
      updateRamEstimate();
    };
    el.ondragstart = () => { state.dragIndex = idx; el.classList.add("dragging"); };
    el.ondragend = () => {
      el.classList.remove("dragging");
      document.querySelectorAll(".tv-tile").forEach(t => t.classList.remove("drag-over"));
    };
    el.ondragover = (e) => { e.preventDefault(); el.classList.add("drag-over"); };
    el.ondragleave = () => el.classList.remove("drag-over");
    el.ondrop = (e) => {
      e.preventDefault();
      if (state.dragIndex === null || state.dragIndex === idx) return;
      const moved = state.apps.splice(state.dragIndex, 1)[0];
      state.apps.splice(idx, 0, moved);
      state.dragIndex = null;
      renderTiles();
    };
    box.appendChild(el);
  });

  const addBtn = document.createElement("div");
  addBtn.className = "tv-tile tile-add";
  addBtn.textContent = "+";
  addBtn.onclick = openAddModal;
  box.appendChild(addBtn);
}

function openAddModal() {
  $("addAppModal").classList.add("open");
  renderModalAppList(state.installedTvApps.length ? state.installedTvApps : COMMON_TV_APPS);
}

function renderModalAppList(list) {
  const box = $("tvAppsList");
  box.innerHTML = "";
  list.forEach(item => {
    if (state.apps.some(a => a.pkg === item.pkg)) return;
    const row = document.createElement("div");
    row.className = "pkg-row";
    row.innerHTML = `<div><div class="pkg-name">${item.label}</div><div class="pkg-desc">${item.pkg}</div></div>
      <button class="btn btn-ok">+</button>`;
    row.querySelector("button").onclick = () => {
      state.apps.push({ pkg: item.pkg, label: item.label });
      renderTiles();
      updateRamEstimate();
      row.remove();
    };
    box.appendChild(row);
  });
}

function updatePreview() {
  const preview = $("tvPreview");
  const dim = $("dimRange").value;
  $("dimVal").textContent = dim + "%";
  $("prevSub").textContent = $("subtitleInput").value;

  // Clock alignment
  const cw = $("tvClockWrap");
  cw.classList.remove("pos-center", "pos-right");
  const cpos = $("clockPosSelect").value;
  if (cpos === "center") cw.classList.add("pos-center");
  else if (cpos === "right") cw.classList.add("pos-right");

  // Background + dim (dim applies to Custom photo only, matching Optimizer APK)
  if (state.selectedWp === "Custom" && state.optimizedDataUrl) {
    preview.style.background = `url("${state.optimizedDataUrl}") center/cover no-repeat`;
    $("tvDimOverlay").style.background = `rgba(0,0,0,${dim / 100})`;
  } else {
    const p = PRESETS.find(x => x.name === state.selectedWp) || PRESETS[1];
    preview.style.background = p.css;
    $("tvDimOverlay").style.background = "rgba(0,0,0,0)";
  }

  const quicks = [...document.querySelectorAll(".q-chk:checked")].map(c => c.value);
  let icons = "";
  if (quicks.includes("bluetooth")) icons += "🟦 ";
  if (quicks.includes("sound")) icons += "🔊 ";
  if (quicks.includes("picture")) icons += "🖼️ ";
  icons += "📶";
  $("prevQuick").textContent = icons;
  updateLiveClock();
  updateRamEstimate();
}

function renderSwatches() {
  const box = $("wpSwatches");
  box.innerHTML = "";
  PRESETS.forEach(p => {
    const btn = document.createElement("button");
    btn.className = "swatch" + (state.selectedWp === p.name ? " active" : "");
    btn.innerHTML = `<span class="swatch-dot" style="background:${p.dot};"></span>${p.name}`;
    btn.onclick = () => {
      state.selectedWp = p.name;
      renderSwatches();
      updatePreview();
    };
    box.appendChild(btn);
  });
}

function renderPackages() {
  const box = $("pkgList");
  if (!state.profilePackages.length) return;
  const dict = I18N[state.lang];
  box.innerHTML = "";
  state.profilePackages.forEach(item => {
    const isOff = state.disabledSet.has(item.pkg);
    const row = document.createElement("div");
    row.className = "pkg-row";
    const riskClass = item.risk === "safe" ? "b-safe" : item.risk === "optional" ? "b-opt" : "b-crit";
    const ramTag = item.ram_mb ? `<span class="badge b-state-off">~${item.ram_mb} MB</span>` : "";
    const stateBadge = state.disabledSet.size > 0
      ? `<span class="badge ${isOff ? "b-state-off" : "b-state-on"}">${isOff ? "OFF" : "ON"}</span>`
      : "";
    const actionBtn = item.risk === "critical"
      ? `<span class="badge b-crit">${dict.locked}</span>`
      : isOff
        ? `<button class="btn btn-ok" onclick="togglePkg('${item.pkg}', true)">${dict.btn_enable}</button>`
        : `<button class="btn btn-danger" onclick="togglePkg('${item.pkg}', false)">${dict.btn_disable}</button>`;

    row.innerHTML = `
      <div class="pkg-info">
        <div class="pkg-name">${item.pkg} <span class="badge ${riskClass}">${item.risk}</span> ${ramTag} ${stateBadge}</div>
        <div class="pkg-desc">${item[state.lang] || item.es}</div>
      </div>
      <div>${actionBtn}</div>
    `;
    box.appendChild(row);
  });
}

window.togglePkg = async (pkg, enable) => {
  const args = enable
    ? ["shell", "pm", "enable", "--user", "0", pkg]
    : ["shell", "pm", "disable-user", "--user", "0", pkg];
  const res = await runAdbCmd(args);
  if (res.ok) {
    if (enable) state.disabledSet.delete(pkg);
    else state.disabledSet.add(pkg);
    renderPackages();
    updateRamEstimate();
  }
};

async function loadBackups() {
  try {
    const res = await api("/api/backups");
    const box = $("backupList");
    box.innerHTML = "";
    if (!res.backups || !res.backups.length) {
      box.innerHTML = `<p class="subtitle" style="margin:0;">No hay backups todavía / No backups yet.</p>`;
      return;
    }
    res.backups.forEach(b => {
      const row = document.createElement("div");
      row.className = "pkg-row";
      row.innerHTML = `
        <div class="pkg-info">
          <div class="pkg-name">${b.filename} <span class="badge b-state-on">${b.model}</span></div>
          <div class="pkg-desc">${b.created_at} · Home: ${b.home || "auto"} · Disabled: ${b.disabled_count}</div>
        </div>
        <button class="btn btn-warn" onclick="restoreBackup('${b.filename}')">${I18N[state.lang].btn_restore}</button>
      `;
      box.appendChild(row);
    });
  } catch (e) {}
}

window.restoreBackup = async (filename) => {
  const adb_path = $("adbPath").value.trim() || "adb";
  logTerm(`Restoring backup ${filename} ...`);
  const res = await api("/api/backup/restore", { filename, adb_path });
  logTerm(res.output || (res.ok ? "[Restored]" : "[Error]"));
};

async function init() {
  document.querySelectorAll(".nav-btn").forEach(btn => {
    btn.onclick = () => {
      document.querySelectorAll(".nav-btn").forEach(b => b.classList.remove("active"));
      document.querySelectorAll(".tab").forEach(t => t.classList.remove("active"));
      btn.classList.add("active");
      $(btn.dataset.tab).classList.add("active");
    };
  });

  document.querySelectorAll(".lang-btn").forEach(b => {
    b.onclick = () => {
      applyLang(b.dataset.lang);
      api("/api/config", { lang: b.dataset.lang }).catch(() => {});
    };
  });

  try {
    const ping = await api("/api/ping");
    if (ping.ok) {
      $("bridgeDot").classList.add("online");
      $("bridgeStatus").dataset.i18n = "bridge_on";
    }
    const cfg = await api("/api/config");
    $("tvIp").value = cfg.tv_ip || "";
    $("adbPath").value = cfg.adb_path || "adb";
    $("dimRange").value = cfg.dim ?? 35;
    $("subtitleInput").value = cfg.subtitle || "";
    $("clockSelect").value = cfg.clock || "auto";
    $("clockPosSelect").value = cfg.clockpos || "left";
    $("autoTvSelect").value = cfg.autotv ? "1" : "0";
    state.selectedWp = cfg.wallpaper_mode || "Dusk";
    if (Array.isArray(cfg.apps) && cfg.apps.length) state.apps = cfg.apps;
    applyLang(cfg.lang || "es");

    const profs = await api("/api/profiles");
    if (profs.profiles && profs.profiles.length) {
      state.allProfiles = profs.profiles;
      const sel = $("profileSelect");
      sel.innerHTML = "";
      profs.profiles.forEach(p => {
        const opt = document.createElement("option");
        opt.value = p.id;
        opt.textContent = p.name;
        sel.appendChild(opt);
      });
      sel.onchange = () => selectProfileById(sel.value);
      selectProfileById("generic-android-tv");
    }
    loadBackups();
  } catch (e) {
    $("bridgeStatus").dataset.i18n = "bridge_off";
    applyLang("es");
  }

  renderSwatches();
  renderTiles();
  updatePreview();
  setInterval(updateLiveClock, 30000);

  // Connection & Backup
  $("btnSaveCfg").onclick = async () => {
    await api("/api/config", { tv_ip: $("tvIp").value.trim(), adb_path: $("adbPath").value.trim() });
    logTerm("[Saved] studio/data/config.json updated.");
  };
  $("btnConnect").onclick = async () => {
    const ip = $("tvIp").value.trim();
    if (!ip) { logTerm("[!] Please enter your TV IP first (e.g. 192.168.1.50:5555)"); return; }
    const res = await runAdbCmd(["connect", ip]);
    if (res.ok) { await detectTvAndSelectProfile(); if (state.apps.length === 0) await syncTvApps(true); }
  };
  $("btnDevices").onclick = async () => {
    const res = await runAdbCmd(["devices"]);
    if (res.ok) { await detectTvAndSelectProfile(); if (state.apps.length === 0) await syncTvApps(true); }
  };
  $("btnGrantPerm").onclick = () => runAdbCmd(["shell", "pm", "grant", "com.optimizer.tvhome", "android.permission.READ_EXTERNAL_STORAGE"]);
  $("btnReboot").onclick = () => runAdbCmd(["reboot"]);
  $("btnCreateBackup").onclick = async () => {
    const adb_path = $("adbPath").value.trim() || "adb";
    logTerm("Creating TV state backup ...");
    const res = await api("/api/backup/create", { adb_path });
    logTerm(res.output || "[Done]");
    loadBackups();
  };
  $("btnRefreshBackups").onclick = loadBackups;

  // Studio events
  ["dimRange", "subtitleInput", "clockSelect", "clockPosSelect"].forEach(id => $(id).oninput = updatePreview);
  document.querySelectorAll(".q-chk").forEach(c => c.onchange = updatePreview);
  ["cropRes", "cropZoom", "cropX", "cropY"].forEach(id => $(id).oninput = processCrop);

  $("wpFile").onchange = (e) => {
    const file = e.target.files[0];
    if (!file) return;
    const reader = new FileReader();
    reader.onload = () => {
      const img = new Image();
      img.onload = () => {
        state.rawImage = img;
        state.selectedWp = "Custom";
        $("cropBox").classList.add("show");
        renderSwatches();
        processCrop();
      };
      img.src = reader.result;
    };
    reader.readAsDataURL(file);
  };

  $("btnSyncApps").onclick = () => syncTvApps(true);

  $("btnApplyAll").onclick = async () => {
    const adb_path = $("adbPath").value.trim() || "adb";
    if (state.selectedWp === "Custom" && state.optimizedDataUrl) {
      logTerm(`Pushing optimized wallpaper (~${state.optimizedKB} KB) to /sdcard/Pictures/fondo_tv.png ...`);
      const up = await api("/api/upload_wallpaper", { image_data: state.optimizedDataUrl, adb_path });
      logTerm(up.output || (up.ok ? "[Wallpaper pushed]" : "[Upload error]"));
    }
    const dim = $("dimRange").value;
    const sub = $("subtitleInput").value.trim() || "none";
    const clock = $("clockSelect").value;
    const clockpos = $("clockPosSelect").value;
    const autotv = $("autoTvSelect").value;
    const quicks = [...document.querySelectorAll(".q-chk:checked")].map(c => c.value).join(",") || "none";
    const appsCsv = state.apps.map(a => a.pkg).join(",") || "auto";

    await api("/api/config", {
      wallpaper_mode: state.selectedWp, dim: Number(dim),
      subtitle: sub === "none" ? "" : sub, clock, clockpos, autotv: autotv === "1",
      apps: state.apps
    });

    await runAdbCmd([
      "shell", "am", "start", "-n", "com.optimizer.tvhome/com.ansub.tvhome.MainActivity",
      "--es", "apps", appsCsv,
      "--es", "wallpaper", state.selectedWp,
      "--es", "dim", String(dim),
      "--es", "subtitle", sub,
      "--es", "clock", clock,
      "--es", "clockpos", clockpos,
      "--es", "quick", quicks,
      "--es", "autotv", autotv,
      "--es", "reload", "1"
    ]);
  };

  // Add App Modal
  $("btnCloseModal").onclick = () => $("addAppModal").classList.remove("open");
  $("btnAddCustomApp").onclick = () => {
    const pkg = $("customAppPkg").value.trim();
    const label = $("customAppLabel").value.trim() || pkg;
    if (!pkg) return;
    if (!state.apps.some(a => a.pkg === pkg)) {
      state.apps.push({ pkg, label });
      renderTiles();
      updateRamEstimate();
    }
    $("customAppPkg").value = "";
    $("customAppLabel").value = "";
  };
  $("btnFetchTvApps").onclick = async () => {
    const res = await syncTvApps(false);
    if (res.ok && res.apps.length) renderModalAppList(res.apps);
  };

  // Debloat
  $("btnLoadPkgs").onclick = async () => {
    const res = await runAdbCmd(["shell", "pm", "list", "packages", "-d"]);
    if (res.ok) {
      state.disabledSet = new Set(res.output.split(/\r?\n/).map(l => l.replace("package:", "").trim()).filter(Boolean));
      renderPackages();
      updateRamEstimate();
    }
  };
  $("btnProfileSafe").onclick = async () => {
    for (const item of state.profilePackages.filter(x => x.risk === "safe")) await togglePkg(item.pkg, false);
  };
  $("btnProfileMax").onclick = async () => {
    for (const item of state.profilePackages.filter(x => x.risk === "safe" || x.pkg === "com.google.android.katniss")) await togglePkg(item.pkg, false);
  };
  $("btnRestoreAll").onclick = async () => {
    for (const item of state.profilePackages.filter(x => x.risk === "safe")) await togglePkg(item.pkg, true);
  };

  // RAM Monitor
  $("btnAnalyzeRam").onclick = async () => {
    const res = await runAdbCmd(["shell", "dumpsys", "meminfo"]);
    if (!res.ok) return;
    const lines = res.output.split(/\r?\n/);
    const total = lines.find(l => l.includes("Total RAM:"));
    const free = lines.find(l => l.includes("Free RAM:"));
    const used = lines.find(l => l.includes("Used RAM:"));
    if (total) {
      $("ramStats").style.display = "grid";
      $("ramTotal").textContent = (total.match(/[\d,]+K/) || ["-"])[0];
      $("ramFree").textContent = (free && free.match(/[\d,]+K/) || ["-"])[0];
      $("ramUsed").textContent = (used && used.match(/[\d,]+K/) || ["-"])[0];
    }
    const pssIdx = lines.findIndex(l => l.includes("Total PSS by process:"));
    const box = $("ramProcesses");
    box.innerHTML = "";
    if (pssIdx >= 0) {
      for (let i = pssIdx + 1; i < Math.min(pssIdx + 22, lines.length); i++) {
        const line = lines[i].trim();
        if (!line || !line.includes("K:")) break;
        const [mem, proc] = line.split("K:");
        const row = document.createElement("div");
        row.className = "pkg-row";
        row.innerHTML = `<span class="pkg-name">${proc.trim()}</span><span class="badge b-state-on">${mem.trim()} KB</span>`;
        box.appendChild(row);
      }
    }
  };

  // APK Dropzone
  const drop = $("apkDrop");
  const apkInput = $("apkFile");
  drop.onclick = () => apkInput.click();
  drop.ondragover = (e) => { e.preventDefault(); drop.classList.add("dragover"); };
  drop.ondragleave = () => drop.classList.remove("dragover");
  drop.ondrop = (e) => { e.preventDefault(); drop.classList.remove("dragover"); if (e.dataTransfer.files[0]) handleApk(e.dataTransfer.files[0]); };
  apkInput.onchange = (e) => { if (e.target.files[0]) handleApk(e.target.files[0]); };

  async function handleApk(file) {
    logTerm(`Installing ${file.name} ...`);
    const reader = new FileReader();
    reader.onload = async () => {
      const adb_path = $("adbPath").value.trim() || "adb";
      const res = await api("/api/install_apk", { filename: file.name, apk_data: reader.result, adb_path });
      logTerm(res.output || (res.ok ? "[APK Installed]" : "[Install failed]"));
    };
    reader.readAsDataURL(file);
  }

  // Terminal
  $("termForm").onsubmit = async (e) => {
    e.preventDefault();
    const val = $("termInput").value.trim();
    if (!val) return;
    $("termInput").value = "";
    await runAdbCmd(null, val);
  };
  $("btnClearTerm").onclick = () => { $("termOut").textContent = ""; };
  $("btnCopyTerm").onclick = () => navigator.clipboard.writeText($("termOut").textContent);
}

init();
