// Template editorial A5 — Caderno de Estímulo Cognitivo
// Compilado com --ignore-system-fonts e assets/fonts/ (IBM Plex Sans, Serif, Mono)

#let data-path = sys.inputs.at("data", default: "/content/semana-01.yaml")
#let qr-dir = sys.inputs.at("qr_dir", default: "/build/qr")
#let semana = yaml(data-path)

// Paleta editorial (pensada para ficar bonita em cores e nítida em preto e branco)
#let cor-tinta = rgb("#1F2421")
#let cor-primaria = rgb("#2D5A43")       // verde trilha
#let cor-secundaria = rgb("#9A5B2F")     // terracota suave
#let cor-suave = rgb("#5E6660")          // texto secundário
#let cor-fundo-caixa = rgb("#F5F3EE")    // papel areia muito claro
#let cor-borda = rgb("#D6D1C7")          // divisórias discretas
#let cor-pauta = rgb("#BEB8AD")          // linhas de escrita (8,5 mm)

// Configuração global da página A5 com margens espelhadas para lombada lateral
#set page(
  paper: "a5",
  margin: (inside: 18mm, outside: 12mm, top: 11.5mm, bottom: 13mm),
  numbering: none,
)

#set text(
  font: "IBM Plex Sans",
  size: 10.5pt,
  fill: cor-tinta,
  lang: "pt",
  region: "BR",
)

#set par(
  leading: 0.68em,
  spacing: 0.85em,
  justify: false,
)

// =====================================================================
// HELPERS VISUAIS E PEDAGÓGICOS
// =====================================================================

#let pautas(linhas: 3, altura: 8.5mm) = {
  block(breakable: false, above: 1.5mm, below: 2mm, width: 100%)[
    #stack(
      dir: ttb,
      spacing: 0pt,
      ..range(linhas).map(_ => box(
        width: 100%,
        height: altura,
        stroke: (bottom: 0.5pt + cor-pauta),
      )),
    )
  ]
}

#let caixinha() = {
  box(
    width: 3.6mm,
    height: 3.6mm,
    stroke: 0.75pt + cor-primaria,
    radius: 0.6mm,
    baseline: 15%,
  )
}

#let arte-topografica() = {
  // Curvas de nível minimalistas no canto superior direito da capa
  place(top + right, dx: 12mm, dy: -11.5mm)[
    #box(width: 62mm, height: 50mm)[
      #place(top + left)[
        #curve(
          stroke: 0.65pt + cor-primaria.transparentize(72%),
          curve.move((18mm, 0mm)),
          curve.cubic((24mm, 12mm), (40mm, 17mm), (62mm, 15mm)),
        )
      ]
      #place(top + left)[
        #curve(
          stroke: 0.65pt + cor-primaria.transparentize(78%),
          curve.move((10mm, 0mm)),
          curve.cubic((18mm, 19mm), (38mm, 26mm), (62mm, 24mm)),
        )
      ]
      #place(top + left)[
        #curve(
          stroke: 0.65pt + cor-primaria.transparentize(84%),
          curve.move((4mm, 4mm)),
          curve.cubic((16mm, 26mm), (40mm, 34mm), (62mm, 32mm)),
        )
      ]
      #place(top + left)[
        #curve(
          stroke: 0.6pt + cor-primaria.transparentize(88%),
          curve.move((2mm, 14mm)),
          curve.cubic((16mm, 34mm), (42mm, 42mm), (62mm, 40mm)),
        )
      ]
      #place(top + left)[
        #curve(
          stroke: (paint: cor-secundaria.transparentize(48%), thickness: 0.9pt, dash: "densely-dashed"),
          curve.move((28mm, 0mm)),
          curve.cubic((33mm, 9mm), (46mm, 12mm), (62mm, 9mm)),
        )
      ]
    ]
  ]
}

#let cabecalho-dia(dia) = {
  grid(
    columns: (1fr, auto),
    align: (bottom + left, bottom + right),
    [
      #text(size: 8pt, weight: "semibold", tracking: 0.08em, fill: cor-primaria)[
        #upper(dia.dia_semana) · DIA #dia.numero DE 5
      ]
      #v(-1.5mm)
      #text(font: "IBM Plex Serif", size: 13.5pt, weight: "semibold", fill: cor-tinta)[
        #dia.titulo
      ]
    ],
    [
      #text(size: 8.5pt, fill: cor-suave)[Data: \_\_\_ / \_\_\_]
    ],
  )
  v(1mm)
  line(length: 100%, stroke: 0.8pt + cor-primaria)
  v(1.6mm)
}

#let cabecalho-pagina-2(dia) = {
  grid(
    columns: (1fr, auto),
    align: (bottom + left, bottom + right),
    text(size: 8pt, weight: "semibold", tracking: 0.06em, fill: cor-suave)[
      #upper(semana.titulo) · DIA #dia.numero (#upper(dia.dia_semana))
    ],
    text(size: 8pt, fill: cor-suave)[
      Continuação
    ],
  )
  v(1mm)
  line(length: 100%, stroke: 0.5pt + cor-borda)
  v(2.2mm)
}

#let titulo-secao(numero, titulo, duracao) = {
  block(above: 1.6mm, below: 1.3mm, breakable: false)[
    #grid(
      columns: (auto, 1fr, auto),
      gutter: 2mm,
      align: (horizon, horizon, horizon),
      box(
        fill: cor-primaria,
        inset: (x: 2.2mm, y: 0.9mm),
        radius: 1mm,
        text(size: 8pt, weight: "bold", fill: white)[#numero],
      ),
      text(size: 10pt, weight: "semibold", fill: cor-primaria)[#titulo],
      text(size: 8pt, fill: cor-suave)[#duracao],
    )
  ]
}

#let render-bloco-visual(bloco) = {
  if bloco == none {
    return
  }
  let tipo = bloco.at("tipo", default: "lista")
  if tipo == "checklist" {
    block(
      width: 100%,
      fill: cor-fundo-caixa,
      stroke: (left: 2pt + cor-primaria),
      inset: (x: 3.5mm, y: 2.6mm),
      radius: (right: 1.5mm),
      above: 1.4mm,
      below: 2.2mm,
    )[
      #if bloco.at("titulo", default: none) != none [
        #text(size: 8.5pt, weight: "semibold", fill: cor-primaria)[#bloco.titulo]
        #v(1mm)
      ]
      #grid(
        columns: (1fr, 1fr),
        column-gutter: 4mm,
        row-gutter: 1.8mm,
        ..bloco.itens.map(item => grid(
          columns: (auto, 1fr),
          column-gutter: 1.8mm,
          align: (top, top),
          box(inset: (top: 0.5mm), caixinha()),
          text(size: 9.5pt)[#item],
        )),
      )
    ]
  } else if tipo == "sequencia" {
    block(
      width: 100%,
      fill: cor-fundo-caixa,
      inset: (x: 3.5mm, y: 2.8mm),
      radius: 1.5mm,
      above: 1.4mm,
      below: 2.2mm,
    )[
      #align(center)[
        #grid(
          columns: bloco.itens.len(),
          column-gutter: 2.5mm,
          ..bloco.itens.map(item => box(
            width: 14mm,
            height: 9mm,
            fill: white,
            stroke: 0.7pt + cor-borda,
            radius: 1.2mm,
            align(center + horizon)[
              #text(font: "IBM Plex Mono", size: 10pt, weight: "semibold")[#item]
            ],
          )),
        )
      ]
    ]
  } else if tipo == "sequencias" {
    block(
      width: 100%,
      fill: cor-fundo-caixa,
      inset: (x: 3.5mm, y: 2.6mm),
      radius: 1.5mm,
      above: 1.4mm,
      below: 2mm,
    )[
      #stack(
        dir: ttb,
        spacing: 2.2mm,
        ..bloco.linhas.map(linha => grid(
          columns: (auto, 1fr),
          column-gutter: 2.5mm,
          align: (horizon, center + horizon),
          text(size: 8.5pt, weight: "semibold", fill: cor-primaria)[#linha.rotulo],
          grid(
            columns: linha.itens.len(),
            column-gutter: 2mm,
            ..linha.itens.map(item => box(
              width: 14.5mm,
              height: 8mm,
              fill: white,
              stroke: 0.7pt + cor-borda,
              radius: 1.2mm,
              align(center + horizon)[
                #text(font: "IBM Plex Mono", size: 9.5pt, weight: "semibold")[#item]
              ],
            )),
          ),
        )),
      )
    ]
  } else if tipo == "tabela" {
    block(width: 100%, above: 1.4mm, below: 2.2mm)[
      #table(
        columns: bloco.colunas.map(_ => 1fr),
        inset: (x: 2.4mm, y: 1.9mm),
        stroke: 0.5pt + cor-borda,
        fill: (x, y) => if y == 0 { cor-fundo-caixa } else { white },
        ..bloco.colunas.map(c => text(size: 8.5pt, weight: "semibold", fill: cor-primaria)[#c]),
        ..bloco.linhas.flatten().map(v => text(size: 9.2pt)[#v]),
      )
    ]
  } else if tipo == "grade" {
    block(
      width: 100%,
      fill: cor-fundo-caixa,
      inset: 2.8mm,
      radius: 1.5mm,
      above: 1.4mm,
      below: 2.2mm,
    )[
      #align(center)[
        #table(
          columns: bloco.linhas.at(0).len(),
          inset: (x: 3.5mm, y: 1.8mm),
          stroke: 0.5pt + cor-borda,
          fill: white,
          align: center + horizon,
          ..bloco.linhas.flatten().map(c => text(font: "IBM Plex Mono", size: 10pt, weight: "semibold")[#c]),
        )
      ]
    ]
  } else if tipo == "cartoes" {
    block(width: 100%, above: 1.4mm, below: 2.2mm)[
      #grid(
        columns: bloco.itens.len(),
        column-gutter: 2mm,
        ..bloco.itens.map(item => box(
          width: 100%,
          fill: cor-fundo-caixa,
          stroke: 0.6pt + cor-borda,
          inset: (x: 1.8mm, y: 2.2mm),
          radius: 1.2mm,
          align(center + horizon)[#text(size: 9.2pt, weight: "medium")[#item]],
        )),
      )
    ]
  } else if tipo == "grupos" {
    block(width: 100%, above: 1.4mm, below: 2mm)[
      #stack(
        dir: ttb,
        spacing: 2mm,
        ..bloco.conjuntos.map(conj => grid(
          columns: (auto, 1fr),
          column-gutter: 2mm,
          align: (horizon, horizon),
          text(size: 8.5pt, weight: "semibold", fill: cor-primaria)[#conj.rotulo],
          grid(
            columns: conj.itens.len(),
            column-gutter: 1.6mm,
            ..conj.itens.map(item => box(
              width: 100%,
              fill: cor-fundo-caixa,
              stroke: 0.6pt + cor-borda,
              inset: (x: 1.4mm, y: 1.9mm),
              radius: 1.2mm,
              align(center + horizon)[#text(size: 8.8pt, weight: "medium")[#item]],
            )),
          ),
        )),
      )
    ]
  }
}

#let caixa-leitura(titulo, texto) = {
  block(
    width: 100%,
    fill: cor-fundo-caixa,
    stroke: (left: 2.2pt + cor-secundaria),
    inset: (x: 3.8mm, y: 2.5mm),
    radius: (right: 1.5mm),
    above: 1.2mm,
    below: 1.8mm,
  )[
    #if titulo != none [
      #text(font: "IBM Plex Serif", size: 10.5pt, weight: "semibold", fill: cor-tinta)[#titulo]
      #v(0.8mm)
    ]
    #set text(font: "IBM Plex Serif", size: 10.2pt, fill: cor-tinta)
    #set par(leading: 0.62em)
    #texto
  ]
}

#let rodape-numero(num, lado) = {
  place(
    bottom + lado,
    dy: 8mm,
    text(size: 8pt, fill: cor-suave)[#num],
  )
}

#let termometro-rodape(dia) = {
  let qr-file = qr-dir + "/dia-" + str(dia.numero) + ".svg"
  block(
    width: 100%,
    stroke: (top: 0.6pt + cor-borda),
    inset: (top: 3mm),
    breakable: false,
  )[
    #grid(
      columns: (1fr, 20mm),
      column-gutter: 3.5mm,
      align: (top + left, center + horizon),
      [
        #text(size: 8pt, weight: "semibold", tracking: 0.05em, fill: cor-primaria)[
          COMO FOI HOJE?
        ]
        #v(1.5mm)
        #text(size: 8.8pt)[
          #caixinha() #h(1mm) Tranquilo #h(3.5mm)
          #caixinha() #h(1mm) Bom desafio #h(3.5mm)
          #caixinha() #h(1mm) Cansativo
        ]
        #v(1mm)
        #text(size: 8.2pt, fill: cor-suave)[Anotação livre:]
        #pautas(linhas: 2, altura: 8mm)
      ],
      [
        #align(center)[
          #image(qr-file, width: 17.5mm)
          #v(0.5mm)
          #text(size: 6.5pt, fill: cor-suave)[Solucionário\ Dia #dia.numero]
        ]
      ],
    )
  ]
}

// =====================================================================
// PÁGINA 1 — CAPA SEMANAL EDITORIAL (ÍMPAR: lombada à esquerda)
// =====================================================================
#arte-topografica()

#block(height: 100%, width: 100%)[
  #v(2mm)
  #box(
    fill: cor-fundo-caixa,
    stroke: 0.6pt + cor-borda,
    inset: (x: 3.2mm, y: 1.4mm),
    radius: 1.2mm,
    text(size: 7.5pt, weight: "semibold", tracking: 0.09em, fill: cor-primaria)[
      #upper(semana.programa)
    ],
  )

  #v(7mm)
  #text(size: 9.5pt, weight: "semibold", tracking: 0.14em, fill: cor-secundaria)[
    #upper(semana.titulo)
  ]
  #v(1.2mm)
  #text(font: "IBM Plex Serif", size: 22pt, weight: "bold", fill: cor-tinta)[
    #semana.subtitulo
  ]
  #v(2.8mm)
  #line(length: 26mm, stroke: 2pt + cor-primaria)

  #if semana.at("destinataria", default: none) != none [
    #v(3.8mm)
    #text(size: 7.5pt, weight: "semibold", tracking: 0.12em, fill: cor-suave)[
      PREPARADO PARA
    ]
    #v(-1.2mm)
    #text(font: "IBM Plex Serif", size: 14.5pt, weight: "semibold", fill: cor-primaria)[
      #semana.destinataria
    ]
  ]

  #v(4mm)
  #set text(font: "IBM Plex Serif", size: 10.4pt, fill: cor-suave)
  #set par(leading: 0.65em)
  #semana.mensagem_capa

  #v(4.2mm)
  #block(
    width: 100%,
    fill: cor-fundo-caixa,
    stroke: (left: 2.5pt + cor-primaria),
    inset: (x: 4mm, y: 3.2mm),
    radius: (right: 1.5mm),
  )[
    #text(font: "IBM Plex Sans", size: 7.5pt, weight: "semibold", tracking: 0.08em, fill: cor-primaria)[
      HORIZONTE 2027 · RUMO ÀS PROVAS
    ]
    #v(2.2mm)
    #grid(
      columns: (1fr, auto, 1fr, auto, 1fr),
      align: center + horizon,
      column-gutter: 1mm,
      [
        #box(width: 2.4mm, height: 2.4mm, radius: 50%, fill: cor-primaria)
        #v(0.8mm)
        #text(font: "IBM Plex Sans", size: 8.2pt, weight: "semibold", fill: cor-tinta)[Golden Run]
        #v(-1.2mm)
        #text(font: "IBM Plex Sans", size: 7.2pt, fill: cor-suave)[11/05/2027]
      ],
      line(length: 6mm, stroke: 0.7pt + cor-borda),
      [
        #box(width: 2.2mm, height: 2.2mm, radius: 50%, stroke: 0.9pt + cor-primaria, fill: white)
        #v(0.8mm)
        #text(font: "IBM Plex Sans", size: 8.2pt, weight: "medium", fill: cor-tinta)[La Misión 35k]
        #v(-1.2mm)
        #text(font: "IBM Plex Sans", size: 7.2pt, fill: cor-suave)[13/08/2027]
      ],
      line(length: 6mm, stroke: 0.7pt + cor-borda),
      [
        #box(width: 2.2mm, height: 2.2mm, radius: 50%, stroke: 0.9pt + cor-primaria, fill: white)
        #v(0.8mm)
        #text(font: "IBM Plex Sans", size: 8.2pt, weight: "medium", fill: cor-tinta)[UTMB Paraty]
        #v(-1.2mm)
        #text(font: "IBM Plex Sans", size: 7.2pt, fill: cor-suave)[25/09/2027]
      ],
    )
    #if semana.at("foco_semana", default: none) != none [
      #v(2mm)
      #line(length: 100%, stroke: 0.4pt + cor-borda)
      #v(1.2mm)
      #text(font: "IBM Plex Sans", size: 8.4pt, fill: cor-suave)[#semana.foco_semana]
    ]
  ]

  #v(1fr)

  #text(font: "IBM Plex Sans", size: 8pt, weight: "semibold", tracking: 0.08em, fill: cor-primaria)[
    REGISTRO DA SEMANA
  ]
  #v(2mm)
  #grid(
    columns: (1fr, 1fr),
    column-gutter: 5mm,
    text(font: "IBM Plex Sans", size: 9.2pt, fill: cor-suave)[Início: \_\_\_ / \_\_\_ / \_\_\_\_],
    text(font: "IBM Plex Sans", size: 9.2pt, fill: cor-suave)[Conclusão: \_\_\_ / \_\_\_ / \_\_\_\_],
  )

  #v(4.2mm)
  #text(font: "IBM Plex Sans", size: 8pt, weight: "semibold", tracking: 0.08em, fill: cor-primaria)[
    MEU RITMO (SEGUNDA A SEXTA)
  ]
  #v(1.8mm)
  #grid(
    columns: (1fr, 1fr, 1fr, 1fr, 1fr),
    column-gutter: 2mm,
    ..semana.dias.map(d => box(
      width: 100%,
      stroke: 0.6pt + cor-borda,
      radius: 1.2mm,
      inset: (y: 2.2mm, x: 1.5mm),
      align(center)[
        #text(font: "IBM Plex Sans", size: 7.5pt, weight: "semibold", fill: cor-suave)[#upper(d.dia_curto)]
        #v(1.6mm)
        #caixinha()
      ],
    )),
  )

  #v(4mm)
  #align(center)[
    #text(font: "IBM Plex Sans", size: 7.8pt, fill: cor-suave)[
      Sem cronômetro · 10 a 15 minutos por dia · Feito para escrever à mão
    ]
  ]
]
#rodape-numero("1", right)

// =====================================================================
// PÁGINAS 2 A 11 — 5 SESSÕES DIÁRIAS (2 PÁGINAS A5 POR DIA)
// =====================================================================
#for dia in semana.dias {
  let pag-esq = dia.numero * 2
  let pag-dir = dia.numero * 2 + 1

  // --- PÁGINA 1 DO DIA (PAR: página esquerda, lombada à direita) ---
  pagebreak()
  block(height: 100%, width: 100%)[
    #cabecalho-dia(dia)

    // 1. Aquecimento / Olho Vivo
    #titulo-secao("1", dia.aquecimento.titulo, dia.aquecimento.duracao)
    #text(size: 10pt)[#dia.aquecimento.enunciado]
    #render-bloco-visual(dia.aquecimento.at("visual", default: none))
    #if dia.aquecimento.at("pergunta", default: none) != none [
      #text(size: 9.8pt, weight: "medium")[#dia.aquecimento.pergunta]
    ]
    #if dia.aquecimento.at("linhas", default: 0) > 0 {
      pautas(linhas: dia.aquecimento.linhas, altura: 8.5mm)
    }

    #v(1mm)

    // 2. Leitura e Escrita Guiada
    #titulo-secao("2", dia.leitura.titulo, dia.leitura.duracao)
    #if dia.leitura.at("texto", default: none) != none {
      caixa-leitura(dia.leitura.at("titulo_texto", default: none), dia.leitura.texto)
    }
    #if dia.leitura.at("visual", default: none) != none {
      render-bloco-visual(dia.leitura.visual)
    }
    #for (idx, q) in dia.leitura.perguntas.enumerate() {
      block(breakable: false, above: 1.5mm, below: 1mm)[
        #text(size: 9.8pt, weight: "medium")[#(idx + 1). #q.enunciado]
        #pautas(linhas: q.linhas, altura: 8.5mm)
      ]
    }
  ]
  rodape-numero(str(pag-esq), left)

  // --- PÁGINA 2 DO DIA (ÍMPAR: página direita, lombada à esquerda) ---
  pagebreak()
  block(height: 100%, width: 100%)[
    #cabecalho-pagina-2(dia)

    // 3. Na Ponta do Lápis / Cotidiano
    #titulo-secao("3", dia.raciocinio.titulo, dia.raciocinio.duracao)
    #text(size: 10.2pt)[#dia.raciocinio.contexto]
    #if dia.raciocinio.at("visual", default: none) != none {
      render-bloco-visual(dia.raciocinio.visual)
    }

    #for (idx, item) in dia.raciocinio.itens.enumerate() {
      block(breakable: false, above: 2.5mm, below: 1.5mm)[
        #text(size: 10pt, weight: "medium")[#item.rotulo #item.enunciado]
        #if item.at("caixa_rascunho", default: false) [
          #v(1.5mm)
          #box(
            width: 100%,
            height: item.at("altura_caixa_mm", default: 26) * 1mm,
            stroke: (paint: cor-borda, thickness: 0.6pt, dash: "dashed"),
            radius: 1.5mm,
            inset: 2.5mm,
          )[
            #text(size: 7.5pt, fill: cor-suave)[Espaço livre para contas ou rascunho]
          ]
        ]
        #if item.at("linhas", default: 0) > 0 {
          pautas(linhas: item.linhas, altura: 8.5mm)
        }
      ]
    }

    #v(1fr)
    #termometro-rodape(dia)
  ]
  rodape-numero(str(pag-dir), right)
}

// =====================================================================
// PÁGINA 12 — FECHAMENTO SEMANAL / CONTRACAPA (PAR: lombada à direita)
// =====================================================================
#pagebreak()
#let qr-semana = qr-dir + "/semana.svg"
#block(height: 100%, width: 100%)[
  #text(size: 8.5pt, weight: "semibold", tracking: 0.08em, fill: cor-primaria)[
    FECHAMENTO · #upper(semana.titulo)
  ]
  #v(1mm)
  #text(font: "IBM Plex Serif", size: 15pt, weight: "bold", fill: cor-tinta)[
    Balanço da Semana
  ]
  #v(1.5mm)
  #line(length: 100%, stroke: 0.8pt + cor-primaria)

  #v(3.5mm)
  #text(size: 10pt)[
    Mais uma semana concluída no seu ritmo. Antes de guardar este caderno, anote com calma suas impressões para afinarmos juntos a próxima semana:
  ]

  #v(3.5mm)
  #text(size: 9.8pt, weight: "semibold", fill: cor-primaria)[
    1. O que você mais gostou de fazer esta semana?
  ]
  #pautas(linhas: 3, altura: 8.5mm)

  #v(2mm)
  #text(size: 9.8pt, weight: "semibold", fill: cor-primaria)[
    2. Alguma atividade pareceu leve demais ou cansativa demais?
  ]
  #pautas(linhas: 3, altura: 8.5mm)

  #v(2mm)
  #text(size: 9.8pt, weight: "semibold", fill: cor-primaria)[
    3. Uma pequena conquista ou detalhe que chamou sua atenção esta semana:
  ]
  #pautas(linhas: 3, altura: 8.5mm)

  #v(1fr)
  #block(
    width: 100%,
    fill: cor-fundo-caixa,
    stroke: 0.6pt + cor-borda,
    radius: 1.8mm,
    inset: 3.5mm,
  )[
    #grid(
      columns: (22mm, 1fr),
      column-gutter: 4mm,
      align: (center + horizon, horizon + left),
      image(qr-semana, width: 20mm),
      [
        #text(size: 9pt, weight: "semibold", fill: cor-primaria)[
          Solucionário Comentado da Semana
        ]
        #v(1mm)
        #text(size: 8.6pt, fill: cor-suave)[
          Aponte a câmera do celular para conferir as resoluções comentadas e os pontos-chave de autocorreção de todos os 5 dias.
        ]
      ],
    )
  ]
]
#rodape-numero("12", left)
