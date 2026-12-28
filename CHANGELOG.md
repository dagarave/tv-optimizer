# Changelog — TV Optimizer & TV Optimizer Studio

## [v3.4.2] - 2026-12-28
### Fixed & Improved / Corregido y Mejorado
- **Aplicar fondo en 1 clic desde la tarjeta de previsualización:** el botón se adapta automáticamente al tipo de fondo elegido (**`🎨 Aplicar degradado en la TV`**, **`🚩 Subir y aplicar bandera en la TV`** o **`🖼️ Subir y aplicar foto en la TV`**).
- **Aplicación independiente del fondo (`/api/optimizer/apply_background`):** sube y aplica la foto, bandera o degradado al instante en el televisor sin necesidad de pulsar el botón de la otra tarjeta y sin tocar reloj, subtítulo ni aplicaciones.

---

## [v3.4.1] - 2026-12-28
### Improved / Mejorado
- **Estado visual claro en la lista de Debloat:** cada servicio muestra ahora una etiqueta explícita (**`● ACTIVO en TV`** en verde o **`○ DESACTIVADO`** en naranja con fila atenuada) y botones sin ambigüedad (`Desactivar app` / `Reactivar app`).
- **Consumo de RAM real y estimado por servicio:** muestra entre paréntesis la memoria PSS real que ocupa el proceso en ese instante (`en RAM ahora: X MB`) o su ahorro estimado (`estimado: ~X-Y MB`) si está en reposo.

---

## [v3.4.0] - 2026-12-28
### Added / Añadido
- **⚡ Modo Turbo de Interfaz:** control rápido de escala de animaciones (`Normal 1x`, `Rápido 0.5x`, `Instantáneo 0x`) en la pestaña 3, 100 % seguro y multimarca.
- **📊 Escáner Top 10 consumidores de RAM y 🧹 Limpiar 2.º plano:** consulta los 10 procesos con mayor PSS (`dumpsys meminfo`) y libera memoria al vuelo (`am kill-all` + `pm trim-caches`) sin desactivar paquetes.
- **🔓 Cesión de Inicio en 1 clic para Android TV 10/11:** si Android retiene `com.google.android.tvlauncher`, la pestaña 4 ofrece un botón reversible (`pm disable-user`) protegido contra Google TV (`launcherx`).
- **➕ Añadir apps desde el simulador 16:9 y 🚩 Fondos degradados de banderas:** botón interactivo `+ Añadir` dentro de la vista previa, arrastre desde la lista de apps al simulador y 12 fondos degradados de banderas (España y principales países de GitHub).

---

## [v3.3.3] - 2026-12-28
### Added / Añadido
- **Gestión inteligente de Launchers (Android TV 10/11+):** soporte para `RoleManager` (`android.app.role.HOME`), detección dinámica de actividades HOME de cualquier marca y botones con estado real (**`✅ Inicio actual`** deshabilitado vs. **`Poner como Inicio`**).
- **Verificación honesta del cambio de Inicio:** Studio comprueba inmediatamente qué resuelve Android (`resolve-activity`) tras solicitar el cambio y avisa si el sistema retuvo el launcher de fábrica.

---

## [v3.3.2] - 2026-12-28
### Added / Añadido
- **Utilidades de depuración multimarca en la pestaña 1:** nuevos botones **📸 Capturar y Copiar Snapshot**, **🧹 Limpiar Logcat** y **📡 Capturar y Copiar Logcat** para diagnosticar cualquier televisor Android TV / Google TV.
### Fixed / Corregido
- **Caché del navegador eliminada:** cabeceras `Cache-Control: no-store` en `server.py` para evitar avisos falsos de versión desactualizada.
- **Reparación no invasiva:** el botón de reparación de servicios críticos ya no reinstala paquetes que ya están activos y respeta el launcher configurado.
- Retirado `com.xiaomi.android.tvsetup.partnercustomizer` del perfil automático de limpieza Xiaomi.

---

## [v3.3.1] - 2026-12-28
### Fixed / Corregido
- **Fix definitivo del botón `CH LIST` en Xiaomi (`MiTV-MSSP2`):** `com.mitv.tvhome.michannel` y `com.xiaomi.mitv.tvmanager` han sido retirados del perfil de limpieza Xiaomi y añadidos al **Hard-Lock** del servidor para impedir su desactivación accidental.
- **Botón de recuperación en 1 clic (`🔧 Reparar CH LIST y Power`):** nuevo botón en la pestaña 1 (y endpoint `POST /api/diagnostics/fix_xiaomi`) que reactiva automáticamente toda la cadena crítica de mando, `CH LIST` y encendido en reposo de Xiaomi.

---

## [v3.3] - 2026-12-28
### Added / Añadido
- **Interfaz 100 % bilingüe (Español / English):** selector instantáneo `ES / EN` en la cabecera de Studio, incluyendo toda la pestaña **5. Ayuda / Help**.
- **Personalización interactiva por arrastre (Drag & Drop):**
  - Arrastrar el reloj directamente en la vista previa 16:9 a las zonas Izquierda, Centro o Derecha.
  - Clic directo en el mensaje de bienvenida / subtítulo en la vista previa para editarlo.
  - Arrastrar las tarjetas de aplicaciones en la vista previa para reordenarlas y botón `×` para quitarlas.
  - Selector de formato de reloj (`Automático`, `24 h`, `12 h`, `Oculto`) y accesos rápidos (`Bluetooth`, `Sonido`, `Imagen`).
- **Documentación y soporte de repositorio:** `README.md` bilingüe, `CHANGELOG.md`, `.gitignore` blindado para backups locales y formulario `.github/ISSUE_TEMPLATE/bug_report.yml`.

### Fixed / Corregido
- Sincronización completa de parámetros de `am start` entre `studio/server.py` v3.3 y `MainActivity.java` (`reload`, `stamp`, `clock`, `clockpos`, `dim`, `subtitle`, `quick`, `apps`, `gradient`, `wallpaper`).

---

## [v3.2] - 2026-12-28
### Added / Añadido
- Botones **📋 Copiar lista** y **⬇️ Exportar .txt** en el Explorador de todos los paquetes.
- Notificaciones flotantes (*toasts*) no bloqueantes y soporte de historial (`↑`/`↓`) en la terminal ADB.
- Control de oscurecimiento de fondo (`dim`) con vista previa en vivo sin alterar el JPG exportado.

### Fixed / Corregido
- **Paquetes críticos ya desactivados:** ahora muestran el botón rojo **🔓 Reactivar (Crítico)** en lugar de quedar bloqueados sin acción (detectado con `com.xiaomi.mitv.updateservice`).
- **Hard-Lock ampliado con auditoría real de `MiTV-MSSP2`:** protegidos todos los *overlays* `.rro`, `com.android.shell`, `networkstack.*`, `wifi.resources*`, `packageinstaller`, `permissioncontroller`, `externalstorage`, `providers.media`, `webview`, `mitv.service`, `com.mediatek.tvinputservice.arbitratorservice` y `com.optimizer.tvhome`.

---

## [v3.1] - 2026-12-28
### Added / Añadido
- **Monitor de Memoria RAM en Vivo** en cabecera, pestaña de personalización (guía de resolución según RAM libre) y pestaña de Debloat (`RAM actual`, `referencia`, `ganancia neta`, `último cambio`) con `am force-stop` automático al desactivar.
- **Terminal ADB redimensionable** por arrastre vertical con memoria de altura y botón de colapsar/expandir.
- **Pestaña de Ayuda integrada** y **Explorador de todos los paquetes** con búsqueda y filtros.
- Previsualización 16:9 en vivo con los **14 degradados exactos** de `MainActivity.java`, reloj y tarjetas.

---

## [v3.0] - 2026-12-28
### Fixed / Corregido (Blindaje Xiaomi / MediaTek)
- **Fix definitivo del fallo de encendido en reposo (Power / STR) en Xiaomi:** eliminado por completo `pm uninstall` de la gestión de launchers y debloat; se usa `set-home-activity` manteniendo `com.google.android.tvlauncher` intacto y `pm disable-user` reversible.
- **Fix del botón `CH LIST` en Xiaomi:** Hard-Lock sobre `com.mitv.tvhome.atv`, `com.mediatek.hotkey.dispatcher` y `com.mediatek.wwtv.tvcenter`.
- **Parches en `MainActivity.java`:** autoarranque TDT diferido 3 s (`Handler.postDelayed`) y desactivado por defecto; `TvInputManager.TvInputCallback` para entradas HDMI en MediaTek; decodificación de fondos en **`RGB_565`** (mitad de RAM GPU).
- **CI/CD en GitHub Actions:** workflow `build-optimizer.yml` corregido con Android SDK 34, ruta `out/optimizer.apk` y publicación automática en *Releases*.
