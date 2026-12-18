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

## Formato de Impressão (A4 → A5 *cut-and-stack*)

Cada semana gera dois PDFs em `build/`:

1. `semana-XX-a5.pdf` — 12 páginas A5 sequenciais (ideal para leitura em tela e revisão).
2. `semana-XX-a4-impressao.pdf` — 6 páginas A4 paisagem (3 folhas frente e verso) em imposição **cut-and-stack** com marcas discretas de corte central (`148,5 mm`).

Ordem das páginas na impressão frente e verso (**virar na borda curta / short-edge**):

| Folha A4 | Frente (Esq \| Dir) | Verso (Esq \| Dir) |
| :--- | :---: | :---: |
| Folha 1 | `1 \| 7` | `8 \| 2` |
| Folha 2 | `3 \| 9` | `10 \| 4` |
| Folha 3 | `5 \| 11` | `12 \| 6` |

Basta cortar o maço ao meio na linha central e colocar a **pilha esquerda sobre a pilha direita** para obter as 6 folhas A5 na ordem exata `1..12`, já com margens espelhadas para lombada/encadernação lateral.

## Configuração Inicial

1. Crie o ambiente virtual e instale as dependências travadas (inclui o compilador **Typst**):
   ```bash
   python3 -m venv .venv
   .venv/bin/pip install -r requirements.lock
   ```
2. Copie `.env.example` para `.env` e ajuste `SITE_BASE_URL` com a URL do seu GitHub Pages.
3. Gere os PDFs de uma semana (A5 sequencial + A4 *cut-and-stack* pronto para impressão):
   ```bash
   .venv/bin/python scripts/build_week.py content/semana-01.yaml
   ```
   *(Se a impressora exigir virada na borda longa em vez da borda curta, adicione `--duplex long`.)*
4. Atualize o site estático do solucionário online em `docs/` (GitHub Pages):
   ```bash
   .venv/bin/python scripts/build_site.py
   ```
