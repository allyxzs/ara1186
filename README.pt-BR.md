# ARA 1186 — Guia de Solidão

[English](README.md) · **Português** · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

> Uma trilha marcada para sair dos dias solitários — atividades pequenas no seu nível de energia.

## O que faz

Um guia semanal de atividades pequenas (em casa, ao ar livre, online) conforme energia e vontade social. Interface em inglês, português e espanhol — seletor na página, preferência salva em localStorage, inglês padrão.

Demonstração determinística offline (dados fictícios, datas de referência fixas):

```bash
./bin/ara1186 demo
./bin/ara1186 analyze exemplo/dados.json
```

![print](assets/print.png)

![grafico](assets/grafico.svg)

## Como rodar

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

## Testes

```bash
make test   # core, server and EN/PT/ES i18n + README link checks
make check  # tests + grafico.svg byte diff + demo + example
```

## Privacidade

Local and private: binds only `127.0.0.1:11860`, no external network, no CDN, no telemetry, no account. Your entries never leave this machine; nothing is stored unless you save it yourself.

## Limites honestos

Limites honestos: isto é um apoio privado de autorreflexão, não é terapia, diagnóstico nem orientação médica, e não substitui profissional qualificado ou serviço de apoio. Se algum dia sentir que pode se machucar, procure imediatamente o serviço de emergência local ou uma pessoa de confiança. Nada sai desta máquina.

## Licença

MIT — Copyright (c) 2026 allyxzs. See [LICENSE](LICENSE).
