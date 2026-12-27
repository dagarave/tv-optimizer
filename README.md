# TV Optimizer & Studio ⚡📺

> **Español** | **[English below](#english)**

Suite abierta de control ADB por navegador + **Optimizer**, un fork ultraligero de [`tv-detox`](https://github.com/Ansub/tv-detox) diseñado para revivir televisores Android TV con poca RAM (como Xiaomi Mi TV con 1.5 GB de RAM).

### ✨ Qué incluye
* **Optimizer Launcher (`com.optimizer.tvhome`):** ~55 KB, sin anuncios ni recomendaciones, soporte para foto de fondo propia, oscurecimiento configurable, texto de bienvenida y autoarranque opcional en TDT/Antena.
* **TV Optimizer Studio (`studio/`):** Aplicación web local (ES/EN) con servidor Python sin dependencias externas:
  * **Backup y Restauración en 1 clic** del estado de tu TV antes de tocar nada.
  * **Personalizador en vivo** con barra de apps ordenable por arrastrar y soltar, recorte/optimización de fotos a 16:9 y estimador de RAM en tiempo real.
  * **Debloat seguro** con candado en paquetes críticos (CH LIST, Wi-Fi, HDMI/TDT).
  * **Monitor de RAM (PSS) bajo demanda**, instalador de `.apk` y terminal ADB integrada.

### 🚀 Cómo usarlo (Paso a paso)
1. **Requisitos:** [Python 3](https://www.python.org/) y [Android Platform Tools (ADB)](https://developer.android.com/tools/releases/platform-tools).
2. **Activa ADB en tu TV:** *Ajustes → Preferencias del dispositivo → Información → pulsa 7 veces en Compilación*. Entra en *Opciones de desarrollador* y activa **Depuración USB** y **Depuración de red**.
3. **Descarga el proyecto** (*Code → Download ZIP*) y descomprímelo.
4. **Arranca Studio:** Haz doble clic en `studio/start_studio.bat` (Windows) o ejecuta `python3 studio/server.py` (Linux/macOS). Se abrirá `http://localhost:8765`.
5. **Haz un Backup primero:** En la pestaña **Conexión y Backup**, conecta a la IP de tu TV y pulsa **Crear Backup de la TV ahora**.
6. **Instala `optimizer.apk`:** Descárgalo desde la sección **Releases** (o **Actions**) de este repositorio y arrástralo a la pestaña **Instalar APKs**.

### ⚠️ Aviso de responsabilidad (Disclaimer)
Este software se distribuye **"tal cual" (AS IS)** bajo licencia abierta, con fines educativos y de optimización personal. Aunque incluye bloqueos de seguridad y sistema de copia de seguridad/restauración, **el uso de comandos ADB y la desactivación de paquetes del sistema se realizan bajo la exclusiva responsabilidad del usuario**. Haz siempre un backup antes de aplicar cambios y desactiva la depuración ADB al terminar.

---

<a name="english"></a>
## English

Open-source web ADB control suite + **Optimizer**, an ultra-lightweight fork of [`tv-detox`](https://github.com/Ansub/tv-detox) built to revive low-RAM Android TVs (such as 1.5 GB RAM Xiaomi Mi TVs).

### ✨ Features
* **Optimizer Launcher (`com.optimizer.tvhome`):** ~55 KB, zero ads, custom local wallpaper support, adjustable dark overlay, optional subtitle, and Live TV auto-boot.
* **TV Optimizer Studio (`studio/`):** Local bilingual (ES/EN) web app powered by a zero-dependency Python 3 server:
  * **One-click TV Backup & Restore** before making any changes.
  * **Live Customizer** with drag-and-drop app bar, 16:9 photo cropper/optimizer, and live RAM estimator.
  * **Safe Debloat** with locked critical system packages.
  * **On-demand RAM (PSS) monitor**, drag-and-drop `.apk` installer, and live ADB terminal.

### 🚀 Quick Start
1. **Requirements:** [Python 3](https://www.python.org/) and [Android Platform Tools (ADB)](https://developer.android.com/tools/releases/platform-tools).
2. **Enable ADB on your TV:** *Settings → Device Preferences → About → click Build 7 times*. In *Developer Options*, enable **USB Debugging** and **Network Debugging**.
3. **Download** this repository and unzip it.
4. **Launch Studio:** Double-click `studio/start_studio.bat` (Windows) or run `python3 studio/server.py` (macOS/Linux). Open `http://localhost:8765`.
5. **Backup first:** Connect to your TV IP and click **Create TV Backup now** before modifying packages.
6. **Install `optimizer.apk`:** Download it from **Releases** (or **Actions**) and drop it into the **Install APKs** tab.

### ⚠️ Disclaimer
This tool is provided **"AS IS"** without warranty of any kind. Although it includes safety locks and backup/restore features, **using ADB and disabling system packages is strictly at your own risk**. Always create a backup before making changes and disable ADB debugging when finished.
