# Transhumanism Futures Atlas · ara2070

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

![logo](assets/logo.svg)

> Mapeie o espectro do aprimoramento, da terapia à transformação.

Atlas de tecnologias de aprimoramento humano e debates: pontue benefício, evidência, acesso, reversibilidade e consentimento contra risco de segurança.

## O que faz

A local-first Python agent (standard library only, zero dependencies) with a dark premium dashboard — enhancement spectrum, accent `#4ade80` — in English, Portuguese and Spanish. It scores six dimensions (0–5, weighted; the risk dimension is inverted) into a 0–100 index with a band, strongest drivers and next actions:

- **Benefício esperado** (4/5 in the demo)
- **Evidência clínica** (2/5 in the demo)
- **Acesso equitativo** (2/5 in the demo)
- **Reversibilidade** (3/5 in the demo)
- **Consentimento informado** (4/5 in the demo)
- **Risco de segurança** (3/5 in the demo, risco)

## Demo determinística

```text
ara2070 Transhumanism Futures Atlas — demo (fictional, 2026-12-18)
- Expected benefit: 4/5
- Clinical evidence: 2/5
- Equitable access: 2/5
- Reversibility: 3/5
- Informed consent: 4/5
- Safety risk: 3/5 (risk)
Index: 57.5/100 — Contested middle of the spectrum
Next actions:
- Strengthen clinical evidence before relying on this scenario.
- Strengthen equitable access before relying on this scenario.
- Reduce safety risk with explicit safeguards and review.
Note: Atlas for discussion, not medical advice. Enhancement claims need clinical evidence and professional guidance; none is provided here.
```

![print](assets/print.png)

## Gráfico

![grafico](assets/grafico.svg)

## Como rodar

```sh
./bin/ara2070 demo
./bin/ara2070 assess exemplo/cenario.json
./bin/ara2070 grafico assets/grafico.svg   # TypeScript agents print the SVG to stdout
./bin/ara2070 serve   # http://127.0.0.1:20700
./bin/ara2070 --version
make check
```

## API

- `GET /api/health` → `{"ok":true,"agente":"ara2070","porta":20700}`
- `GET /api/demo` → deterministic demo result as JSON
- `POST /api/assess` with `{"values":{...0-5 per dimension...}}` → score, band, drivers, recommendation codes

## Testes

`make check` runs the test suite (including trilingual UI/README checks), verifies `assets/grafico.svg` byte-for-byte against the `grafico` command, and runs the demo and the example assessment.

## Privacidade

Binds only to `127.0.0.1:20700`. No external network, no CDN, no telemetry, no accounts. Your inputs never leave this machine.

## Limites honestos

Atlas para discussão, não orientação médica. Alegações de aprimoramento exigem evidência clínica e orientação profissional; nenhuma é fornecida aqui. The index is a transparent weighted average of your own 0–5 judgements — garbage in, garbage out. Demo data is fictional and fixed (2026-12-18).

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
