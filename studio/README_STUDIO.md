# TV Optimizer Studio

## Español
1. Descomprime la carpeta `studio/` dentro de tu repositorio `Documentos/tv-optimizer/`.
2. Añade estas líneas al final de tu archivo `.gitignore` para que tus fotos privadas y tu IP local **nunca** se suban a GitHub:
```text
studio/data/config.json
studio/data/wallpapers/*
!studio/data/wallpapers/.gitkeep
studio/apks/*
!studio/apks/.gitkeep
```
3. Haz doble clic en **`studio/start_studio.bat`** (o ejecuta `python studio/server.py`). Se abrirá la web automáticamente en `http://localhost:8765`.

## English
1. Unzip the `studio/` folder into your `tv-optimizer/` repository root.
2. Add the ignore rules above to `.gitignore` so personal wallpapers and local IP settings are never committed.
3. Run `python studio/server.py` (or double-click `studio/start_studio.bat`) and open `http://localhost:8765`.
