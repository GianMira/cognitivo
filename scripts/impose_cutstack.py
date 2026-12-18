#!/usr/bin/env python3
"""Impõe páginas A5 em folhas A4 paisagem no esquema cut-and-stack (cortar ao meio e empilhar).

Fluxo físico (sem dobrar):
1. Imprima o PDF gerado em papel A4 paisagem, frente e verso.
   - Modo padrão (--duplex short): virar na borda curta (short-edge).
   - Modo alternativo (--duplex long): virar na borda longa (long-edge, verso rotacionado 180°).
2. Com o maço empilhado na ordem de saída, corte todas as folhas A4 ao meio
   na linha central vertical (148,5 mm), seguindo as marcas discretas de corte.
3. Coloque a pilha ESQUERDA em cima da pilha DIREITA.
   Resultado: folhas A5 em ordem sequencial perfeita (1..N), prontas para
   espiral, fichário ou grampo lateral.
"""

from __future__ import annotations

import argparse
import io
import math
from pathlib import Path

import typst
from pypdf import PageObject, PdfReader, PdfWriter, Transformation

# Dimensões exatas em PostScript points (1 mm = 72 / 25.4 pt)
MM_TO_PT = 72.0 / 25.4
A4_W = 297.0 * MM_TO_PT  # 841.8898 pt (paisagem)
A4_H = 210.0 * MM_TO_PT  # 595.2756 pt
HALF_W = A4_W / 2.0      # 148.5 mm = 420.9449 pt

CUT_MARKS_TYPST = """
#set page(width: 297mm, height: 210mm, margin: 0mm, fill: none)
#place(top + left, dx: 148.5mm, dy: 0mm)[
  #line(angle: 90deg, length: 5mm, stroke: 0.45pt + luma(140))
]
#place(bottom + left, dx: 148.5mm, dy: 0mm)[
  #line(angle: 90deg, length: 5mm, stroke: 0.45pt + luma(140))
]
""".strip()


def make_cut_marks_page() -> PageObject:
    """Compila uma folha A4 transparente com marcas discretas de corte central em 148,5 mm."""
    pdf_bytes = typst.compile(CUT_MARKS_TYPST.encode("utf-8"))
    overlay_reader = PdfReader(io.BytesIO(pdf_bytes))
    return overlay_reader.pages[0]


def place_page(
    target: PageObject,
    src: PageObject | None,
    slot: str,
    rotate_180: bool = False,
) -> None:
    """Posiciona uma página A5 na metade 'left' ou 'right' da folha A4 paisagem."""
    if src is None:
        return

    src_w = float(src.mediabox.width)
    src_h = float(src.mediabox.height)

    # Centraliza a página A5 (148 mm) dentro da meia folha A4 (148,5 mm)
    offset_x = (HALF_W - src_w) / 2.0
    offset_y = (A4_H - src_h) / 2.0
    slot_x = 0.0 if slot == "left" else HALF_W

    if not rotate_180:
        tx = slot_x + offset_x
        ty = offset_y
        transform = Transformation().translate(tx=tx, ty=ty)
    else:
        # Rotaciona 180° em torno da origem e translada para o slot desejado
        tx = slot_x + offset_x + src_w
        ty = offset_y + src_h
        transform = Transformation().rotate(180).translate(tx=tx, ty=ty)

    target.merge_transformed_page(src, transform)


def build_imposition_plan(num_pages: int, duplex: str) -> list[dict]:
    """Calcula a tabela de distribuição de páginas A5 em folhas A4 cut-and-stack."""
    total = math.ceil(num_pages / 4) * 4
    sheets = total // 4
    half = total // 2

    plan: list[dict] = []
    for s in range(sheets):
        f_left = 2 * s + 1
        f_right = half + 2 * s + 1
        if duplex == "short":
            b_left = half + 2 * s + 2
            b_right = 2 * s + 2
            b_rot = False
        else:
            b_left = 2 * s + 2
            b_right = half + 2 * s + 2
            b_rot = True

        plan.append(
            {
                "sheet": s + 1,
                "front": (f_left, f_right),
                "back": (b_left, b_right),
                "back_rotate_180": b_rot,
            }
        )
    return plan


def impose_cutstack(
    input_pdf: Path,
    output_pdf: Path,
    duplex: str = "short",
    cut_marks: bool = True,
) -> list[dict]:
    reader = PdfReader(str(input_pdf))
    num_pages = len(reader.pages)
    plan = build_imposition_plan(num_pages, duplex)

    def get_page(page_num: int) -> PageObject | None:
        return reader.pages[page_num - 1] if 1 <= page_num <= num_pages else None

    cut_marks_overlay = make_cut_marks_page() if cut_marks else None

    writer = PdfWriter()
    writer.pdf_header = reader.pdf_header or "%PDF-1.7"

    for entry in plan:
        # Frente da folha A4
        front = PageObject.create_blank_page(width=A4_W, height=A4_H)
        place_page(front, get_page(entry["front"][0]), "left", rotate_180=False)
        place_page(front, get_page(entry["front"][1]), "right", rotate_180=False)
        if cut_marks_overlay is not None:
            front.merge_page(cut_marks_overlay)
        writer.add_page(front)

        # Verso da folha A4
        back = PageObject.create_blank_page(width=A4_W, height=A4_H)
        place_page(
            back,
            get_page(entry["back"][0]),
            "left",
            rotate_180=entry["back_rotate_180"],
        )
        place_page(
            back,
            get_page(entry["back"][1]),
            "right",
            rotate_180=entry["back_rotate_180"],
        )
        if cut_marks_overlay is not None:
            back.merge_page(cut_marks_overlay)
        writer.add_page(back)

    output_pdf.parent.mkdir(parents=True, exist_ok=True)
    with output_pdf.open("wb") as f:
        writer.write(f)

    return plan


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Impõe PDF A5 em folhas A4 paisagem (cut-and-stack)."
    )
    parser.add_argument("input_pdf", type=Path, help="PDF A5 sequencial de entrada")
    parser.add_argument("output_pdf", type=Path, help="PDF A4 cut-and-stack de saída")
    parser.add_argument(
        "--duplex",
        choices=("short", "long"),
        default="short",
        help="Modo frente e verso na impressora: 'short' (borda curta, padrão) ou 'long' (borda longa).",
    )
    parser.add_argument(
        "--no-cut-marks",
        action="store_true",
        help="Omite marcas centrais de corte.",
    )
    args = parser.parse_args()

    plan = impose_cutstack(
        args.input_pdf,
        args.output_pdf,
        duplex=args.duplex,
        cut_marks=not args.no_cut_marks,
    )

    print(f"Imposição cut-and-stack concluída ({args.duplex}-edge): {args.output_pdf}")
    for entry in plan:
        fl, fr = entry["front"]
        bl, br = entry["back"]
        rot = " (180°)" if entry["back_rotate_180"] else ""
        print(
            f"  Folha A4 #{entry['sheet']}: Frente [{fl:>2} | {fr:>2}]  ·  Verso [{bl:>2} | {br:>2}]{rot}"
        )


if __name__ == "__main__":
    main()
