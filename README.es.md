# ARA 1186 — Guía contra la Soledad

[English](README.md) · [Português](README.pt-BR.md) · **Español**

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

> Un sendero marcado para salir de los días solitarios — actividades pequeñas según tu energía.

## Qué hace

Una guía semanal de actividades pequeñas (en casa, al aire libre, en línea) según energía y ganas sociales. Interfaz en inglés, portugués y español — selector en la página, preferencia guardada en localStorage, inglés por defecto.

Demostración determinista sin conexión (datos ficticios, fechas de referencia fijas):

```bash
./bin/ara1186 demo
./bin/ara1186 analyze exemplo/dados.json
```

![print](assets/print.png)

![grafico](assets/grafico.svg)

## Cómo ejecutarlo

```bash
./bin/ara1186 serve   # http://127.0.0.1:11860
./bin/ara1186 --version
make check
```

Language: Python (standard library only, zero dependencies). Layout: zigzag forest-trail steps down the page, guide panel at the trailhead; palette accent `#4ade80` on a dark premium dashboard.

## API local

- `GET /api/health` → `{"ok":true,"agente":"ara1186","porta":11860}`
- `GET /api/demo`
- `POST /api/analyze` with JSON like `{"energy":2,"social":2,"activities":[{"name":"Walk","setting":"outdoor","energy":2,"social":1,"minutes":25,"done":false}]}`

## Pruebas

```bash
make test   # core, server and EN/PT/ES i18n + README link checks
make check  # tests + grafico.svg byte diff + demo + example
```

## Privacidad

Local and private: binds only `127.0.0.1:11860`, no external network, no CDN, no telemetry, no account. Your entries never leave this machine; nothing is stored unless you save it yourself.

## Límites honestos

Límites honestos: esto es un apoyo privado de autorreflexión, no es terapia, diagnóstico ni consejo médico, y no sustituye a un profesional cualificado ni a un servicio de apoyo. Si alguna vez sientes que podrías hacerte daño, contacta de inmediato con emergencias locales o una persona de confianza. Nada sale de esta máquina.

## Licencia

MIT — Copyright (c) 2026 allyxzs. See [LICENSE](LICENSE).
