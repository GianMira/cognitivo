#!/usr/bin/env python3
"""Gera o site estático do Solucionário Comentado em docs/ para publicação no GitHub Pages."""

from __future__ import annotations

import html
from pathlib import Path

import yaml

ROOT_DIR = Path(__file__).resolve().parent.parent
CONTENT_DIR = ROOT_DIR / "content"
DOCS_DIR = ROOT_DIR / "docs"

CSS = """
:root {
  --bg: #faf8f4;
  --surface: #ffffff;
  --surface-soft: #f5f3ee;
  --ink: #1f2421;
  --muted: #5e6660;
  --primary: #2d5a43;
  --secondary: #9a5b2f;
  --border: #ddd7cc;
}

* { box-sizing: border-box; }

body {
  margin: 0;
  background: var(--bg);
  color: var(--ink);
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
  line-height: 1.6;
  font-size: 16px;
}

.wrap {
  max-width: 720px;
  margin: 0 auto;
  padding: 24px 18px 64px;
}

header.hero {
  border-bottom: 2px solid var(--primary);
  padding-bottom: 16px;
  margin-bottom: 24px;
}

.kicker {
  font-size: 0.78rem;
  font-weight: 700;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--primary);
  margin: 0 0 6px;
}

h1 {
  font-family: Georgia, "Times New Roman", serif;
  font-size: 1.75rem;
  line-height: 1.25;
  margin: 0 0 8px;
}

.subtitle {
  margin: 0;
  color: var(--muted);
  font-size: 0.98rem;
}

.back-link {
  display: inline-block;
  margin-bottom: 14px;
  color: var(--primary);
  text-decoration: none;
  font-weight: 600;
  font-size: 0.92rem;
}

.back-link:hover { text-decoration: underline; }

.tip-box {
  background: var(--surface-soft);
  border-left: 3px solid var(--secondary);
  padding: 12px 14px;
  border-radius: 0 8px 8px 0;
  margin-bottom: 22px;
  font-size: 0.92rem;
  color: var(--muted);
}

.week-card {
  display: block;
  background: var(--surface);
  border: 1px solid var(--border);
  border-left: 4px solid var(--primary);
  border-radius: 10px;
  padding: 18px 20px;
  margin-bottom: 16px;
  text-decoration: none;
  color: inherit;
  transition: transform 0.12s ease, box-shadow 0.12s ease;
}

.week-card:hover {
  transform: translateY(-1px);
  box-shadow: 0 4px 14px rgba(31, 36, 33, 0.06);
}

.week-card h2 {
  font-family: Georgia, "Times New Roman", serif;
  margin: 4px 0 6px;
  font-size: 1.28rem;
}

.week-card p {
  margin: 0;
  color: var(--muted);
  font-size: 0.94rem;
}

details.day-card {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 10px;
  margin-bottom: 14px;
  overflow: hidden;
}

details.day-card[open] {
  border-color: var(--primary);
  box-shadow: 0 4px 16px rgba(45, 90, 67, 0.08);
}

details.day-card summary {
  list-style: none;
  cursor: pointer;
  padding: 16px 18px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  background: var(--surface);
}

details.day-card summary::-webkit-details-marker { display: none; }

.day-meta {
  display: block;
  font-size: 0.76rem;
  font-weight: 700;
  letter-spacing: 0.07em;
  text-transform: uppercase;
  color: var(--primary);
}

.day-title {
  font-family: Georgia, "Times New Roman", serif;
  font-size: 1.12rem;
  font-weight: 700;
  color: var(--ink);
}

.chev {
  color: var(--primary);
  font-weight: 700;
  font-size: 1.1rem;
  transition: transform 0.15s ease;
}

details.day-card[open] .chev { transform: rotate(90deg); }

.day-body {
  padding: 4px 18px 20px;
  border-top: 1px solid var(--border);
}

.sec-block {
  margin-top: 18px;
}

.sec-title {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  font-size: 0.95rem;
  font-weight: 700;
  color: var(--primary);
  margin: 0 0 10px;
}

.badge {
  display: inline-block;
  background: var(--primary);
  color: #fff;
  font-size: 0.75rem;
  font-weight: 700;
  padding: 1px 7px;
  border-radius: 4px;
}

.sol-item {
  background: var(--surface-soft);
  border-radius: 8px;
  padding: 12px 14px;
  margin-bottom: 10px;
}

.sol-item:last-child { margin-bottom: 0; }

.sol-q {
  font-weight: 700;
  font-size: 0.94rem;
  margin: 0 0 6px;
}

.sol-answer {
  margin: 0 0 6px;
  font-size: 0.97rem;
}

.sol-answer strong { color: var(--primary); }

.sol-comment {
  margin: 0;
  color: var(--muted);
  font-size: 0.92rem;
}

.keypoints {
  margin: 6px 0 8px;
  padding-left: 18px;
  font-size: 0.94rem;
}

.keypoints li { margin-bottom: 4px; }

.guide-card {
  background: var(--surface);
  border: 1px solid var(--border);
  border-top: 3px solid var(--secondary);
  border-radius: 10px;
  padding: 18px 20px;
  margin-bottom: 24px;
}

.guide-card h2 {
  font-family: Georgia, "Times New Roman", serif;
  font-size: 1.15rem;
  margin: 0 0 10px;
  color: var(--ink);
}

.guide-list {
  margin: 0;
  padding-left: 18px;
  font-size: 0.94rem;
  color: var(--ink);
}

.guide-list li {
  margin-bottom: 8px;
}

.guide-list li:last-child {
  margin-bottom: 0;
}

.guide-list strong {
  color: var(--primary);
}

footer {
  margin-top: 40px;
  text-align: center;
  font-size: 0.84rem;
  color: var(--muted);
}
""".strip()

HASH_SCRIPT = """
<script>
(function () {
  function openFromHash() {
    var hash = window.location.hash;
    if (!hash) return;
    var target = document.querySelector(hash);
    if (target && target.tagName.toLowerCase() === 'details') {
      document.querySelectorAll('details.day-card').forEach(function (d) {
        d.open = (d === target);
      });
      target.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
  }
  window.addEventListener('hashchange', openFromHash);
  openFromHash();
})();
</script>
""".strip()


def esc(value: str) -> str:
    return html.escape(str(value).strip())


def render_day_card(dia: dict) -> str:
    sol = dia["solucionario"]
    num = dia["numero"]

    # 1. Aquecimento
    aq = sol["aquecimento"]
    aq_html = f"""
      <div class="sec-block">
        <h3 class="sec-title"><span class="badge">1</span> Olho Vivo</h3>
        <div class="sol-item">
          <p class="sol-answer"><strong>Resposta:</strong> {esc(aq['resposta'])}</p>
          <p class="sol-comment">{esc(aq['comentario'])}</p>
        </div>
      </div>
    """

    # 2. Leitura e Escrita
    leitura_items = []
    for item in sol["leitura"]:
        pts = "".join(f"<li>{esc(p)}</li>" for p in item.get("pontos_chave", []))
        pts_html = (
            f'<p class="sol-answer"><strong>Pontos-chave esperados:</strong></p>'
            f'<ul class="keypoints">{pts}</ul>'
            if pts
            else ""
        )
        leitura_items.append(
            f"""
            <div class="sol-item">
              <p class="sol-q">{esc(item['pergunta'])}</p>
              {pts_html}
              <p class="sol-comment">{esc(item['comentario'])}</p>
            </div>
            """
        )
    leitura_html = f"""
      <div class="sec-block">
        <h3 class="sec-title"><span class="badge">2</span> Leitura e Escrita Guiada</h3>
        {''.join(leitura_items)}
      </div>
    """

    # 3. Na Ponta do Lápis
    rac_items = []
    for item in sol["raciocinio"]:
        pts = "".join(f"<li>{esc(p)}</li>" for p in item.get("pontos_chave", []))
        pts_html = f'<ul class="keypoints">{pts}</ul>' if pts else ""
        rac_items.append(
            f"""
            <div class="sol-item">
              <p class="sol-answer"><strong>{esc(item['rotulo'])}</strong> {esc(item['resposta'])}</p>
              {pts_html}
              <p class="sol-comment">{esc(item['comentario'])}</p>
            </div>
            """
        )
    rac_html = f"""
      <div class="sec-block">
        <h3 class="sec-title"><span class="badge">3</span> Na Ponta do Lápis</h3>
        {''.join(rac_items)}
      </div>
    """

    return f"""
    <details class="day-card" id="dia-{num}">
      <summary>
        <div>
          <span class="day-meta">{esc(dia['dia_semana'])} · Dia {num} de 5</span>
          <span class="day-title">{esc(dia['titulo'])}</span>
        </div>
        <span class="chev">›</span>
      </summary>
      <div class="day-body">
        {aq_html}
        {leitura_html}
        {rac_html}
      </div>
    </details>
    """


def render_week_page(semana: dict) -> str:
    destinataria = semana.get("destinataria")
    dest_str = f" · {esc(destinataria)}" if destinataria else ""
    days_html = "\n".join(render_day_card(d) for d in semana["dias"])
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(semana['titulo'])} — Solucionário Comentado</title>
  <link rel="stylesheet" href="../style.css">
</head>
<body>
  <div class="wrap">
    <a class="back-link" href="../">← Todas as semanas</a>
    <header class="hero">
      <p class="kicker">Solucionário Comentado{dest_str}</p>
      <h1>{esc(semana['titulo'])}: {esc(semana['subtitulo'])}</h1>
      <p class="subtitle">Toque no dia que você acabou de concluir para ver as resoluções comentadas e os pontos-chave de autocorreção.</p>
    </header>

    <div class="tip-box">
      Os demais dias ficam fechados para evitar spoilers. Se chegou pelo QR Code de um dia específico, ele se abre automaticamente logo abaixo.
    </div>

    {days_html}

    <footer>
      Caderno de Estímulo Cognitivo · Sem cronômetro, no seu ritmo.
    </footer>
  </div>
  {HASH_SCRIPT}
</body>
</html>
"""


def render_index_page(semanas: list[dict]) -> str:
    cards = []
    for s in semanas:
        slug = s["slug"]
        foco = s.get("foco_semana") or s.get("mensagem_capa", "")
        cards.append(
            f"""
            <a class="week-card" href="./{esc(slug)}/">
              <span class="kicker">{esc(s['titulo'])} · 5 dias</span>
              <h2>{esc(s['subtitulo'])}</h2>
              <p>{esc(foco)}</p>
            </a>
            """
        )

    dest = semanas[0].get("destinataria", "") if semanas else ""
    dest_line = f"Preparado para {esc(dest)}." if dest else ""

    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Solucionário Comentado — Caderno de Estímulo Cognitivo</title>
  <link rel="stylesheet" href="./style.css">
</head>
<body>
  <div class="wrap">
    <header class="hero">
      <p class="kicker">Caderno de Estímulo Cognitivo · Piloto A5</p>
      <h1>Solucionário Comentado</h1>
      <p class="subtitle">{dest_line} Escolha a semana do seu caderno para conferir as resoluções comentadas e os pontos-chave de autocorreção.</p>
    </header>

    <section class="guide-card" aria-label="Como aproveitar seu caderno">
      <p class="kicker">Antes de começar</p>
      <h2>Como aproveitar seu caderno</h2>
      <ul class="guide-list">
        <li><strong>Cantinho tranquilo e sem celular:</strong> escolha um lugar confortável e bem iluminado. Deixe o celular longe ou virado para baixo durante os 10 a 15 minutos — ele só entra no final, para ler o QR Code.</li>
        <li><strong>Um dia por vez, no seu ritmo:</strong> não há cronômetro nem clima de prova. Se algum dia não der para fazer, tudo bem — siga no próximo sem precisar fazer dois dias juntos para compensar.</li>
        <li><strong>Feche a sessão com calma:</strong> coloque a data no topo, faça as duas páginas, marque o termômetro (<em>Como foi hoje?</em>) e então abra o solucionário do dia para conferir.</li>
        <li><strong>Se uma resposta não bater:</strong> não precisa apagar nem reescrever tudo. Leia o comentário com curiosidade e, se quiser, puxe apenas uma setinha ao lado com o ajuste — ou sublinhe no texto o detalhe que passou batido. Nas questões abertas, basta conferir os pontos-chave esperados.</li>
      </ul>
    </section>

    {''.join(cards)}

    <footer>
      Rumo a 2027 · Asics Golden Run · La Misión 35k · UTMB Paraty 35k
    </footer>
  </div>
</body>
</html>
"""


def build_site() -> None:
    semanas: list[dict] = []
    for path in sorted(CONTENT_DIR.glob("semana-*.yaml")):
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        # Publica apenas semanas com solucionário preenchido (ignora protótipos)
        if data.get("dias") and all("solucionario" in d for d in data["dias"]):
            semanas.append(data)

    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    (DOCS_DIR / ".nojekyll").write_text("", encoding="utf-8")
    (DOCS_DIR / "style.css").write_text(CSS + "\n", encoding="utf-8")
    (DOCS_DIR / "index.html").write_text(render_index_page(semanas), encoding="utf-8")

    for semana in semanas:
        week_dir = DOCS_DIR / semana["slug"]
        week_dir.mkdir(parents=True, exist_ok=True)
        (week_dir / "index.html").write_text(
            render_week_page(semana), encoding="utf-8"
        )

    print(
        f"Site estático gerado em {DOCS_DIR.relative_to(ROOT_DIR)}/ "
        f"({len(semanas)} semana(s) publicada(s): {', '.join(s['slug'] for s in semanas)})"
    )


if __name__ == "__main__":
    build_site()
