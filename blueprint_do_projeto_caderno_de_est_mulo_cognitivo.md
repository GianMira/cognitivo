# Caderno de Estímulo Cognitivo (Piloto A5)

Documento de especificação, diretrizes pedagógicas e arquitetura inicial para desenvolvimento local via **Antigravity CLI**.

## 1. Visão Geral e Propósito

Criar um material próprio de estímulo cognitivo diário, inspirado na constância do método Kumon, mas superando suas limitações (repetição mecânica excessiva, falta de interpretação de texto, ausência de contexto real e pressão desconfortável por tempo).

* **Objetivo central:** Preservar e reativar capacidades cognitivas (atenção sustentada, interpretação do entorno, memória de trabalho, raciocínio lógico-matemático e escrita à mão), combatendo a fragmentação de atenção causada pelo uso excessivo de telas.

* **Filosofia:** Obrigatoriedade leve (hábito diário de segunda a sexta), mas **sem cronômetro agressivo** e sem clima de prova escolar. O foco é estimular, dar autonomia e gerar prazer na resolução.

* **Evolução:** Projeto de longo prazo, começando com um **Piloto de 4 Semanas (20 sessões)** para calibrar o nível real e validar o formato.

## 2. Perfil da Usuária e Contexto

* **Perfil:** Mulher, 50 anos, graduação em Administração (nunca exerceu a profissão), sem atividade laboral atual e com tempo livre para uma "lição de casa" diária.

* **Momento atual (Ponto de Partida):** Recomeço. Sinais de dificuldade em interpretar detalhes do entorno e particularidades do cotidiano (provável impacto de tempo excessivo em telas). O início precisa ser **bem leve** para não assustar e sim engajar.

* **Interesses e Rotina (Fio Condutor):** Treina corrida de rua, *trail run*, treinos de tiros, progressivos e treinos de força junto com o marido.

### Arco Narrativo — Calendário de Provas 2027

O universo das corridas servirá como tempero motivador (proporção sugerida: **50% corrida/trilha e 50% cotidiano/curiosidades**):

1. **Asics Golden Run (Maratona):** 11/05/2027 — foco inicial em ritmo de rua, tempo, hidratação e constância.

2. **La Misión (Trail Run 35 km):** 13/08/2027 — transição para leitura de terreno, equipamentos obrigatórios e logística de montanha.

3. **UTMB Paraty (Trail Run 35 km):** 25/09/2027 — altimetria, natureza/história local e planejamento de prova longa.

## 3. Especificações de Formato e Entrega

* **Formato físico:** Caderno **A5** impresso em casa (PDF gerado pelo projeto).

* **Unidade semanal:** Caderno de **12 páginas A5** impresso em **3 folhas A4 (paisagem, frente e verso)** usando imposição **cut-and-stack (cortar ao meio e empilhar, sem dobrar)** — 2 páginas A5 por lado do A4, cortadas ao centro (148,5 mm) e empilhadas (pilha esquerda sobre pilha direita) para encadernação/grampeamento lateral:

  * Página 1: Capa semanal.

  * Páginas 2 a 11: 5 sessões diárias (2 páginas A5 por dia — abrindo lado a lado em página esquerda + página direita).

  * Página 12: Fechamento semanal / contracapa com QR Code geral (ou QR Code individual no rodapé de cada dia).

  * **Margens espelhadas:** Margem interna (lombada) mais larga nas páginas ímpares (esquerda) e pares (direita) para comportar espiral/grampo lateral sem cobrir pautas ou textos.

* **Ergonomia visual:**

  * Fonte legível (11 pt a 12 pt) e margens generosas.

  * **Pautas largas (8 mm a 9 mm)** para estimular a escrita à mão sem sensação de aperto.

  * Sem cara de cartilha infantil nem de apostila árida de concurso.

* **Solucionário Online:**

  * Acessado via **QR Code** discreto no papel.

  * Em vez de gabarito seco, traz **resoluções comentadas** e, nas questões abertas, "pontos-chave esperados" para autocorreção autônoma.

* **Feedback (Termômetro):**

  * Ao final de cada dia, caixinhas simples: `[ ] Tranquilo` | `[ ] Bom desafio` | `[ ] Achei cansativo` + 1 ou 2 linhas de anotação livre.

## 4. Arquitetura Pedagógica (Nível Recomeço)

* **Frequência:** 5 dias por semana (segunda a sexta).

* **Duração alvo no piloto:** 10 a 15 minutos por dia (evoluindo futuramente para 20–30 minutos).

* **Progressão em espiral:** Em vez de repetir blocos mecânicos até atingir velocidade, os conceitos retornam em contextos novos com aumento gradual de complexidade.

### Anatomia de Cada Dia (2 páginas A5)

1. **Aquecimento / Olho Vivo (2–3 min — topo da pág. 1):** Percepção de detalhes, inconsistências em bilhetes/listas, padrões visuais ou conferência de itens. Ataca diretamente a atenção ao entorno.

2. **Leitura e Escrita Guiada (5–6 min — pág. 1):** Microtexto concreto (80 a 120 palavras no início) + 2 perguntas curtas que exijam ler até o ponto final e escrever à mão.

3. **Na Ponta do Lápis / Cotidiano (5–6 min — pág. 2):** Matemática invisível e raciocínio prático (horários de treino, troco, comparação de embalagens, logística de géis/hidratação, agenda).

4. **Termômetro + QR Code (rodapé da pág. 2).**

## 5. Mapa do Piloto (4 Semanas)

* **Semana 1 (Acolhimento):** Deliberadamente confortável. Meta: criar o hábito e terminar os 5 dias com sensação de domínio.

* **Semana 2 (Consolidação):** Mantém o nível leve, mas pede pequenas justificativas por escrito ("por quê?").

* **Semana 3 (Primeiro degrau):** Problemas com duas etapas simples e textos que exigem leitura nas entrelinhas.

* **Semana 4 (Calibragem):** Inclui um "desafio extra" opcional em cada área para mapear facilidades e pontos de atrito sem gerar frustração.

### Esboço da Semana 1

| Dia | Aquecimento (2–3 min) | Leitura e Escrita (5–6 min) | Raciocínio / Cotidiano (5–6 min) | 
| ----- | ----- | ----- | ----- | 
| **Dia 1** | Conferência de lista de itens obrigatórios da mochila de trilha | Microtexto sobre treinos progressivos + 2 perguntas diretas | Soma de tempos de treino (aquecimento + corrida + volta à calma) e horário de término | 
| **Dia 2** | Sequência lógica visual/numérica intuitiva | Leitura de aviso/regulamento curto + resumo em 1 frase | Organização de 3 compromissos numa agenda da manhã | 
| **Dia 3** | Associação de palavras (qual item não pertence ao grupo) | Crônica curta (~100 palavras) + opinião em 2 linhas | Comparação simples entre duas embalagens/preços | 
| **Dia 4** | Atenção visual (contagem/localização em grade pequena) | Leitura de tabela simples (previsão do tempo ou planilha leve) | Cálculo leve com horas, minutos ou ritmo | 
| **Dia 5** | Memória imediata (ler 5 itens, virar a página e recordar) | Escrita livre guiada ("3 coisas que observei esta semana") | Quebra-cabeça lógico leve (ex: ordem de chegada ou posições) | 

## 6. Ambiente de Desenvolvimento e Arquitetura Técnica

### Máquinas Envolvidas (Repositório GitHub Compartilhado)

1. **ONO-SENDAI-DECK:** Alienware M16 R1 | Intel i9 | 32 GB RAM | RTX 4070 (8 GB VRAM) | Windows 11 + **WSL2 (Ubuntu)**.

2. **Dell Inspiron 5590:** **Ubuntu nativo** | 16 GB RAM.

### Padrões de Ambiente e Repositório (Multi-máquina)

* **Sistema Alvo:** 100% **Ubuntu** nas duas máquinas (WSL2 no ONO-SENDAI-DECK + Ubuntu nativo no Dell Inspiron 5590), assumindo Bash e caminhos POSIX em todos os scripts.

* **Diretório no WSL2:** Manter o repositório no filesystem nativo do Linux (`~/projetos/`), evitando `/mnt/c/` para não sofrer com lentidão de I/O ou conflitos de permissão no Git.

* **Reprodutibilidade de PDF:** Versionar as fontes tipográficas diretamente no repositório (`assets/fonts/`) para garantir renderização e quebras de página A5 100% idênticas nas duas máquinas.

* **Dependências:** Ambientes isolados e travados (`pyproject.toml` / `uv.lock` ou `package-lock.json`) para evitar divergências entre os dois PCs.

* **Higiene de Git:** Incluir `.gitattributes` com `* text=auto eol=lf`, `.gitignore` cobrindo arquivos temporários/builds e segredos sempre em `.env` (ignorado pelo Git, com `.env.example` versionado).

### Sugestão de Stack para Implementar no Repositório

* **Conteúdo estruturado:** Arquivos `YAML` ou `Markdown` por semana/dia (separa o conteúdo pedagógico do layout visual, facilitando a criação de novas semanas).

* **Geração de PDF A5 (definida):**

  * **Typst** (binário leve, ultra-rápido no Linux e excelente para diagramação de cadernos A5 com fontes versionadas em `assets/fonts/`).

  * **Imposição cut-and-stack (A4 → A5):** Script Python (`scripts/impose_cutstack.py` com `pypdf`) que distribui as 12 páginas A5 em 3 folhas A4 paisagem frente e verso (com marcas discretas de corte central em 148,5 mm):
    * Folha 1: frente `[1 | 7]` · verso `[8 | 2]`
    * Folha 2: frente `[3 | 9]` · verso `[10 | 4]`
    * Folha 3: frente `[5 | 11]` · verso `[12 | 6]`
    * *(Padrão duplex: virar na borda curta / short-edge; opção `--duplex long` disponível se necessário).*
    * Ao cortar ao meio e colocar a pilha esquerda sobre a direita, as 6 folhas A5 ficam na ordem exata `1..12`.

* **Solucionário Online:**

  * Site estático gerado a partir dos mesmos arquivos de conteúdo (ex: HTML estático simples, Astro ou MkDocs) hospedado gratuitamente no **GitHub Pages**, com geração automática dos **QR Codes** apontando para a URL de cada dia/semana.

## 7. Próximos Passos (Backlog Inicial no Antigravity CLI)

1. Inicializar o repositório Git (com `.gitattributes` e `.gitignore` configurados) e definir a estrutura de pastas (`content/`, `templates/`, `assets/fonts/`, `scripts/`, `docs/` para GitHub Pages).

2. Escolher o motor de PDF (HTML/CSS + WeasyPrint ou Typst) e validar a impressão de teste de 1 livreto A5 em folhas A4 dobradas.

3. Redigir o conteúdo completo da **Semana 1** (5 dias + solucionário comentado).

4. Configurar o script de geração automática de QR Codes apontando para o solucionário no GitHub Pages.

5. Imprimir a Semana 1, aplicar o piloto e coletar o feedback do termômetro diário para calibrar a Semana 2.