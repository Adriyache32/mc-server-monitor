# Changelog
## [Unreleased]
### Fixed
- RCON: una contraseña incorrecta (respuesta con id -1) ya no se acepta como autenticación válida.
- CI: se quita el job de Docker (no existe Dockerfile) y se ejecutan tests reales.
### Added
- Tests con pytest para el cliente RCON y el detector de alertas.
### Changed
- README describe lo que el proyecto hace hoy y una hoja de ruta.
- Dependabot solo para GitHub Actions; se elimina Renovate (duplicaba PRs).
## [1.0.0] - 2026-10-27
### Added
- MCCTL panel Minecraft RCON
- Terminal + GUI (Textual)
- Docker support
- MIT License + CI/CD
