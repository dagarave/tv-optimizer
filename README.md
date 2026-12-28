# 📺 TV Optimizer & TV Optimizer Studio (v3.3.3)

[🇪🇸 Español](#-español) · [🇬🇧 English](#-english)

Suite open-source ligera y segura para **Android TV / Google TV**: incluye el launcher minimalista **TV Optimizer (`com.optimizer.tvhome`)** y la consola web local **TV Optimizer Studio** (Python 3 sin dependencias externas) para personalizar la pantalla de inicio, recortar fondos 16:9 a la resolución real de tu televisor y limpiar bloatware de forma **100 % reversible** midiendo la ganancia real de memoria RAM en vivo.

---

## 🇪🇸 Español

### Estado actual: **v3.3.3 Blindado**
* **Interfaz bilingüe (ES / EN):** selector instantáneo de idioma en la barra superior de Studio, incluida la guía de ayuda completa (`5. ❓ Ayuda`).
* **Personalización visual por arrastre (Drag & Drop):**
  * Arrastra el **reloj** sobre la vista previa 16:9 para fijarlo a la izquierda, centro o derecha (con formato 12 h / 24 h / oculto).
  * Edita el **mensaje de bienvenida / subtítulo** haciendo clic directamente en la vista previa (con espacios y acentos protegidos).
  * **Reordena las aplicaciones arrastrando** sus tarjetas sobre la vista previa 16:9 y activa accesos rápidos (Bluetooth, Sonido, Imagen).
  * **Recortador 16:9 inteligente** bloqueado a la resolución real de tu TV (`wm size`, tope `1920×1080`) con deslizador de oscurecimiento (`dim`), 14 degradados ligeros y renderizado **`RGB_565`** (mitad de consumo de RAM GPU).
* **Monitor de RAM en vivo y ganancia real:** muestra en todo momento la memoria disponible en la cabecera y el saldo neto (`+/- MB`) al desactivar o reactivar paquetes (`pm disable-user` + `am force-stop`).
* **Hard-Lock por código y 0 `pm uninstall`:** protege paquetes críticos del sistema, Wi-Fi, Bluetooth, TDT, `CH LIST`, *overlays* `.rro`, ADB (`com.android.shell`) y launchers originales. Incluye botón rojo **🔓 Reactivar (Crítico)** si un paquete crítico ya estaba desactivado.
* **Modo Mitades (Búsqueda binaria) y Explorador completo:** aísla en 3–4 pasos cualquier paquete conflictivo y permite copiar o exportar la lista de paquetes en `.txt`.
* **Terminal ADB redimensionable:** arrastra el borde superior para ajustar altura y usa `↑`/`↓` para el historial de comandos.

### Inicio rápido
1. **Requisitos en el PC:** Python 3 y Google Platform Tools (`winget install Google.PlatformTools` en Windows).
2. **Prepara la TV (solo la primera vez):** *Ajustes → Información → pulsa 7 veces en Compilación → Opciones para desarrolladores → activa Depuración USB*.
3. **Descarga el APK:** entra en la pestaña **Releases** de este repositorio y descarga `optimizer.apk` (no requiere cuenta de GitHub).
4. **Arranca Studio:** ejecuta `studio/start_studio.bat` (o `python studio/server.py` y abre `http://127.0.0.1:8765`).
5. **Conecta, haz Backup e instala:** introduce la IP de tu TV en la pestaña 1, acepta la depuración USB en pantalla, pulsa **💾 Crear Backup ahora**, arrastra `optimizer.apk` en la pestaña 2 y selecciona **TV Optimizer** como inicio en la pestaña **4. Launchers (Seguro)**.

### Hallazgos verificados y bugs conocidos (Xiaomi / MediaTek `MiTV-MSSP2`)
| Problema detectado | Causa raíz confirmada | Solución aplicada en v3.x |
| :--- | :--- | :--- |
| **El botón Power no enciende tras reposo (STR)** | Desinstalar `com.google.android.tvlauncher` con `pm uninstall` o disparar la TDT síncronamente dentro de `onCreate()`. | Prohibido `pm uninstall`. Optimizer se fija con `set-home-activity` manteniendo el launcher de Google instalado y activo; `autotv` desactivado por defecto y diferido 3 s. |
| **El botón `CH LIST` deja de responder** | Desactivar `com.mitv.tvhome.michannel`, `com.mitv.tvhome.atv`, `com.mediatek.hotkey.dispatcher`, `com.mediatek.wwtv.tvcenter` o `com.xiaomi.mitv.tvmanager`. | Todos estos paquetes están protegidos por **Hard-Lock** en `server.py`. |
| **Entradas HDMI invisibles tras reiniciar** | Registro tardío de entradas en placas MediaTek. | `TvInputManager.TvInputCallback` integrado en `MainActivity.java`. |
| **Error `adb server is out of date` en Windows** | Conflicto con copias obsoletas de `adb.exe` en el `PATH` (p. ej. PhoenixSuit). | Usar las `Google.PlatformTools` oficiales actualizadas. |

> **Recuperación de emergencia (Xiaomi):** si alguna vez el televisor no responde al mando en reposo tras pruebas manuales, desenchúfalo de la corriente **60 segundos completos**, vuélvelo a encender y usa **Restaurar Launcher original** o tu archivo de Backup en Studio.

### Cómo reportar un error
1. En **TV Optimizer Studio → 3. Debloat y RAM**, pulsa **📋 Copiar lista** (o **⬇️ Exportar .txt**).
2. Abre un nuevo **[Issue → Bug Report](../../issues/new?template=bug_report.yml)** indicando marca/modelo de TV, versión de Android TV, RAM libre y los pasos para reproducirlo.

---

## 🇬🇧 English

### Current Release: **v3.3.3 Hardened**
* **Full Bilingual UI (EN / ES):** instant language toggle in the top header, including the complete built-in Help guide (`5. ❓ Help`).
* **Visual Drag-and-Drop Customization:**
  * Drag the **clock** directly inside the 16:9 preview to snap Left, Center, or Right (24h / 12h / Auto / Hidden).
  * Click the **welcome subtitle** in the preview to edit it inline (spaces & accents safely quoted).
  * **Drag app tiles** in the 16:9 preview to reorder your home row and toggle top-right quick shortcuts (Bluetooth, Sound, Picture).
  * **Smart 16:9 Wallpaper Cropper** capped to your TV's real UI size (`wm size`, max `1920×1080`) with photo darkening (`dim`), 14 lightweight gradients, and **`RGB_565`** decoding (half GPU RAM).
* **Live RAM Monitor & Net Gain:** tracks free memory in the header and shows real-time `+/- MB` freed after each debloat action (`pm disable-user` + `am force-stop`).
* **Code-Level Hard-Lock (zero `pm uninstall`):** shields critical system, Wi-Fi, Bluetooth, Live TV, `CH LIST`, `.rro` overlays, ADB (`com.android.shell`), and stock launchers. Includes a one-click **🔓 Re-enable (Critical)** recovery button if a protected package was previously disabled.
* **Half-Split Fault Isolator (Binary Search) & Full Package Explorer:** isolate a faulty package in 3–4 steps and copy/export your filtered package list to `.txt`.
* **Resizable ADB Terminal:** drag the top handle to resize and use `↑`/`↓` for command history.

### Quick Start
1. **PC Prerequisites:** Python 3 and official Google Platform Tools (`winget install Google.PlatformTools` on Windows).
2. **Prepare TV (one-time):** *Settings → About → click Build 7 times → Developer options → enable USB debugging*.
3. **Download APK:** grab `optimizer.apk` directly from the **Releases** tab (no GitHub account required).
4. **Launch Studio:** run `studio/start_studio.bat` (or `python studio/server.py` and open `http://127.0.0.1:8765`).
5. **Connect, Backup & Install:** connect via TV IP in Tab 1, accept USB debugging on TV, click **💾 Create Backup now**, drop `optimizer.apk` in Tab 2, and set **TV Optimizer** as Home in **4. Launchers (Safe)**.

### Verified Hardware Findings (Xiaomi / MediaTek `MiTV-MSSP2`)
* **Standby Power Wake Lockup:** caused by uninstalling `com.google.android.tvlauncher` (`pm uninstall`) or launching Live TV synchronously inside `onCreate()`. Fixed by keeping stock launchers enabled and using `set-home-activity` + deferred `autotv` (OFF by default).
* **`CH LIST` Remote Key:** relies on `com.mitv.tvhome.michannel`, `com.mitv.tvhome.atv`, `com.mediatek.hotkey.dispatcher`, `com.mediatek.wwtv.tvcenter`, and `com.xiaomi.mitv.tvmanager` — all Hard-Locked in Studio (with a 1-click **Fix CH LIST & Power** recovery button).
* **Xiaomi Standby Recovery:** if Power ever fails to wake from standby, unplug mains power for a full **60 seconds**, reboot, and restore the stock launcher or backup from Studio.

### Reporting Bugs
Click **📋 Copy list** (or **⬇️ Export .txt**) in Tab 3 and open a **[Bug Report Issue](../../issues/new?template=bug_report.yml)** with your TV model, Android TV version, free RAM, and reproduction steps.

---

## 🙏 Créditos y Atribución / Credits & Attribution

### 🇪🇸 Español
El launcher **TV Optimizer** (`com.optimizer.tvhome`) parte del código base y concepto minimalista de **[tv-detox](https://github.com/ansub/tv-detox)**, creado originalmente por **[ansub](https://github.com/ansub)** (`com.ansub.tvhome`).

* **Proyecto y APK original:** disponibles en el repositorio oficial [ansub/tv-detox](https://github.com/ansub/tv-detox) (y en su sección de *Releases*).
* **Qué añade este proyecto:** compilación propia (`optimizer.apk`) con soporte de fondos en `RGB_565`, correcciones de estabilidad para placas Xiaomi/MediaTek (`MiTV-MSSP2`), y la suite web local **TV Optimizer Studio** (recortador 16:9, monitor de RAM en vivo, Debloat reversible con *Hard-Lock* y utilidades de depuración).

### 🇬🇧 English
The **TV Optimizer** launcher (`com.optimizer.tvhome`) is built upon the minimalist codebase and concept of **[tv-detox](https://github.com/ansub/tv-detox)**, originally created by **[ansub](https://github.com/ansub)** (`com.ansub.tvhome`).

* **Original project & APK:** available at the official [ansub/tv-detox](https://github.com/ansub/tv-detox) repository (and its *Releases* page).
* **What this project adds:** a dedicated build (`optimizer.apk`) with `RGB_565` wallpaper decoding, Xiaomi/MediaTek (`MiTV-MSSP2`) stability hardening, and the local **TV Optimizer Studio** web console (16:9 cropper, live RAM monitor, reversible Hard-Locked debloat, and debug utilities).
