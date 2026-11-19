# Proyecto Unidad 2 — Seguridad Informática

Auditoría y hardening en laboratorio propio (U. de Talca, 2026-2). Trabajo individual.
Todas las pruebas se realizan solo sobre equipos y redes propias.

## Estructura
- `evidencias/` capturas, pcaps y salidas de herramientas, por ejercicio (ej1, ej2, ej3)
- `app/` código fuente de la app vulnerable (DVWA) y sus correcciones
- `informe/` informe técnico final

## Laboratorio
| Máquina | Rol | IP (Host-Only) |
|---|---|---|
| Kali 2026.2 | Atacante + Docker (DVWA) | 192.168.56.102 |
| Metasploitable2 | Víctima | 192.168.56.103 |
| Anfitrión Windows 11 | VirtualBox | 192.168.56.1 |

## Convención de nombres de evidencia
`ejN_NN_descripcion-corta_AAAAMMDD-HHMM.ext`
Ejemplo: `ej3_01_sqli-login-bypass_20261120-1530.png`
- `ejN`: ejercicio · `NN`: correlativo · descripción en minúsculas con guiones · fecha y hora de la captura
