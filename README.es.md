<p align="center"><img src="assets/demo.gif" alt="ARA 1262 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1262 logo" width="120"></p>

# ARA 1262 — Panel de Contratos Comerciales

**Números de la cartera y logro de la meta, en turquesa vivo.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1262/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1262 visualiza una cartera de contratos comerciales: valor recurrente mensual y anualizado, logro de una meta mensual, concentración en el cliente mayor, pipeline de renovaciones del próximo trimestre y valor por estado.

- Panel turquesa de cartera con control de meta: el logro se recalcula en vivo
- Pipeline de renovaciones del próximo trimestre y concentración en el cliente mayor
- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión, gráfico SVG del propio código

## Interfaz

![ARA 1262](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Ejecutar localmente

Sin dependencias externas. Solo biblioteca estándar. (Python 3, standard library only)

```bash
./bin/ara1262 demo
./bin/ara1262 panel exemplo/carteira.json
./bin/ara1262 grafico assets/grafico.svg
./bin/ara1262 serve   # http://127.0.0.1:12620
make check
```

## Demo determinista

```text
ARA 1262 — Commercial Contract Dashboard (demo, 2026-12-17)
- Construtora Alicerce        17500.00/month  active
- Clínica Vitta               10500.00/month  active
- Farma Boa Praça              8100.00/month  active
- TransLog Sul                 7400.00/month  active
- Hotel Serra                  5300.00/month  pending
- Padaria Central              4000.00/month  active
- Escola Horizonte             3100.00/month  churned
- Café Aroma                   1900.00/month  draft
monthly 47500.00 · annualised 570000.00 · goal 95.0% · top Construtora Alicerce 36.8% · pipeline next quarter 30000.00
```

## Entrada de ejemplo

[`exemplo/carteira.json`](exemplo/carteira.json) — Datos ficticios y fijos (fecha de referencia 2026-12-17), totalmente sin conexión.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1262","porta":12620}` |
| GET | `/api/demo` | resumen de la demo determinista |
| POST | `/api/panel` | análisis principal (cuerpo JSON como el ejemplo) |

## Pruebas

```bash
make check
```

Las pruebas cubren el núcleo, el formato de la API local y la interfaz trilingüe (diccionarios EN/PT/ES con las mismas claves, selector, preferencia guardada, tres README enlazados).

## Privacidad

Funciona solo en 127.0.0.1, solo biblioteca estándar, sin red externa, sin CDN, sin telemetría. Tus números nunca salen de esta máquina.

## Límites honestos

Solo apoyo de simulación y organización: no sustituye a un contador, abogado o asesor financiero, y los datos ficticios de la demo no prueban nada sobre un negocio real. Verifica las cifras en los documentos fuente antes de decidir.

## Licencia

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
