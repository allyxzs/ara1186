# ARA 1186 — Loneliness Guide

**English** · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

> A marked trail out of lonely days — small activities matched to your energy.

## What it does

A weekly guide of small activities (indoor, outdoor, online) matched to energy and social appetite. Interface in English, Portuguese and Spanish — selector in the page, preference saved in localStorage, English by default.

Deterministic offline demo (fictional data, fixed reference dates):

```bash
./bin/ara1186 demo
./bin/ara1186 analyze exemplo/dados.json
```

![print](assets/print.png)

![grafico](assets/grafico.svg)

## Run it

```bash
./bin/ara1186 serve   # http://127.0.0.1:11860
./bin/ara1186 --version
make check
```

Language: Python (standard library only, zero dependencies). Layout: zigzag forest-trail steps down the page, guide panel at the trailhead; palette accent `#4ade80` on a dark premium dashboard.

## Local API

- `GET /api/health` → `{"ok":true,"agente":"ara1186","porta":11860}`
- `GET /api/demo`
- `POST /api/analyze` with JSON like `{"energy":2,"social":2,"activities":[{"name":"Walk","setting":"outdoor","energy":2,"social":1,"minutes":25,"done":false}]}`

## Tests

```bash
make test   # core, server and EN/PT/ES i18n + README link checks
make check  # tests + grafico.svg byte diff + demo + example
```

## Privacy

Local and private: binds only `127.0.0.1:11860`, no external network, no CDN, no telemetry, no account. Your entries never leave this machine; nothing is stored unless you save it yourself.

## Honest limits

Honest limits: this is a private self-reflection aid, not therapy, diagnosis or medical advice, and it does not replace a qualified professional or support service. If you ever feel you might harm yourself, please contact local emergency services or a trusted person right away. Nothing leaves this machine.

## License

MIT — Copyright (c) 2026 allyxzs. See [LICENSE](LICENSE).
