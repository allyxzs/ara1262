<p align="center"><img src="assets/demo.gif" alt="ARA 1262 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1262 logo" width="120"></p>

# ARA 1262 — Painel de Contratos Comerciais

**Números da carteira e atingimento de meta, em turquesa vivo.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1262/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1262 visualiza uma carteira de contratos comerciais: valor recorrente mensal e anualizado, atingimento de uma meta mensal, concentração no maior cliente, pipeline de renovações do próximo trimestre e valor por status.

- Painel turquesa de carteira com slider de meta: atingimento recalcula ao vivo
- Pipeline de renovações do próximo trimestre e concentração no maior cliente
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline, gráfico SVG do próprio código

## Interface

![ARA 1262](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Rodar localmente

Sem dependências externas. Só biblioteca padrão. (Python 3, standard library only)

```bash
./bin/ara1262 demo
./bin/ara1262 panel exemplo/carteira.json
./bin/ara1262 grafico assets/grafico.svg
./bin/ara1262 serve   # http://127.0.0.1:12620
make check
```

## Demo determinística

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

## Entrada de exemplo

[`exemplo/carteira.json`](exemplo/carteira.json) — Dados fictícios e fixos (data de referência 2026-12-17), totalmente offline.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1262","porta":12620}` |
| GET | `/api/demo` | resumo da demo determinística |
| POST | `/api/panel` | análise principal (corpo JSON como o exemplo) |

## Testes

```bash
make check
```

Os testes cobrem o núcleo, o formato da API local e a interface trilíngue (dicionários EN/PT/ES com as mesmas chaves, seletor, preferência salva, três READMEs linkados).

## Privacidade

Roda só em 127.0.0.1, só biblioteca padrão, sem rede externa, sem CDN, sem telemetria. Seus números nunca saem desta máquina.

## Limites honestos

Apoio de simulação e organização apenas: não substitui contador, advogado ou consultor financeiro, e os dados fictícios da demo nada provam sobre um negócio real. Confira os números nos documentos-fonte antes de decidir.

## Licença

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
