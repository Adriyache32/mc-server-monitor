# MCCTL · mc-server-monitor 📊

[![CI](https://github.com/Adriyache32/mc-server-monitor/actions/workflows/ci.yml/badge.svg)](https://github.com/Adriyache32/mc-server-monitor/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![Licencia](https://img.shields.io/badge/licencia-MIT-green)

Panel de escritorio liviano (Python + Tkinter) para monitorear y administrar servidores de Minecraft por **RCON**. Sin dependencias externas: solo la biblioteca estándar de Python.

> Antes el repo se llamaba **MCCTL**. Los enlaces antiguos redirigen aquí; si tienes un clon local, actualízalo con `git remote set-url origin https://github.com/Adriyache32/mc-server-monitor.git`.

## ✨ Qué hace

- **Cliente RCON propio** (protocolo Source RCON): autenticación y envío de comandos.
- **Multi-servidor**: guarda varios servidores en `~/.config/mcctl/servers.json`.
- **Logs en vivo** de servidores locales y lista de jugadores conectados.
- **Detector de actividad sospechosa**: `/op`, `/gamemode`, `/give`, `/stop`, WorldEdit, spam, exploits de libros, TPS bajo, etc., con severidad (BAJA → CRÍTICA).
- **Actividad por jugador**: chateando, comandos, combate, avances.

## 🚀 Uso

Requisitos: Linux con Python 3.10+ y Tk (`sudo apt install python3-tk` o `sudo pacman -S tk`).

```bash
git clone https://github.com/Adriyache32/mc-server-monitor.git
cd mc-server-monitor
./gui/mcctl-gui.sh        # o: python3 gui/mcctl-gui.py
```

En tu `server.properties` activa RCON:

```properties
enable-rcon=true
rcon.port=25575
rcon.password=una-contraseña-segura
```

## 🧪 Tests

```bash
pip install pytest
python -m pytest -v
```

Los tests levantan un servidor RCON falso en localhost para validar autenticación y comandos, y cubren el detector de alertas. Funcionan sin pantalla (Tk se simula si no está disponible).

## 🗺️ Hoja de ruta

- [ ] CLI (`mcctl status`, `mcctl cmd`, `mcctl logs`)
- [ ] Empaquetado con `pyproject.toml` (`pip install`)
- [ ] Alertas a Discord/Telegram
- [ ] Imagen Docker
- [ ] Captura/GIF de demo

## 🏗️ Estructura

```
gui/
├── mcctl-gui.py   # App Tkinter: RCON, Detector, ServerMan y la interfaz
└── mcctl-gui.sh   # Lanzador
tests/             # pytest: RCON con servidor falso + detector
```

## 🤝 Contribuir

Ver [CONTRIBUTING.md](CONTRIBUTING.md).

## 📄 Licencia

MIT — ver [LICENSE](LICENSE).
