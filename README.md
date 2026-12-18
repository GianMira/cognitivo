# Caderno de Estímulo Cognitivo (Piloto A5)

Material autoral de estímulo cognitivo diário (segunda a sexta), em formato físico **A5**, com diagramação via **Typst** e solucionário comentado online (via GitHub Pages + QR Codes).

Consulte a especificação completa em [blueprint_do_projeto_caderno_de_est_mulo_cognitivo.md](blueprint_do_projeto_caderno_de_est_mulo_cognitivo.md).

## Estrutura do Projeto

- `content/` — Conteúdo estruturado (YAML/Markdown) de cada semana, sessões diárias e solucionário comentado.
- `templates/` — Templates **Typst** para diagramação A5 e imposição de livreto para impressão.
- `assets/fonts/` — Fontes tipográficas versionadas no repositório para garantir renderização idêntica entre máquinas.
- `scripts/` — Scripts de build (compilação Typst, imposição para impressão, geração de QR Codes e site estático).
- `docs/` — Site estático do solucionário online (publicação via GitHub Pages).
- `build/` — PDFs e artefatos gerados localmente (ignorado pelo Git).

## Requisitos de Ambiente (Ubuntu / WSL2)

- **Typst** (compilação dos PDFs A5)
- **Python 3.12+** (scripts de imposição, QR Codes e geração do solucionário)
- **Git**

## Configuração Inicial

1. Copie `.env.example` para `.env` e ajuste `SITE_BASE_URL` com a URL do seu GitHub Pages.
2. Os comandos de build serão adicionados conforme o pipeline de Typst e geração do solucionário for configurado.
