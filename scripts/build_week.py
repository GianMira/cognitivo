#!/usr/bin/env python3
"""Compila uma semana (YAML) em PDF A5 sequencial e PDF A4 cut-and-stack pronto para impressão."""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

import segno
import typst
import yaml
from dotenv import load_dotenv
from pypdf import PdfReader

from impose_cutstack import impose_cutstack

ROOT_DIR = Path(__file__).resolve().parent.parent
TEMPLATE_PATH = ROOT_DIR / "templates" / "caderno.typ"
FONTS_DIR = ROOT_DIR / "assets" / "fonts"
BUILD_DIR = ROOT_DIR / "build"


def generate_qr_svg(url: str, dest: Path) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    qr = segno.make(url, error="m")
    qr.save(str(dest), kind="svg", border=1, dark="#1F2421", light=None)


def build_week(yaml_path: Path, duplex: str = "short", cut_marks: bool = True) -> None:
    load_dotenv(ROOT_DIR / ".env")
    base_url = os.getenv(
        "SITE_BASE_URL", "https://SEU-USUARIO.github.io/SEU-REPOSITORIO"
    ).rstrip("/")

    yaml_abs = yaml_path.resolve()
    data = yaml.safe_load(yaml_abs.read_text(encoding="utf-8"))
    slug = data["slug"]

    qr_dir = BUILD_DIR / "qr" / slug
    generate_qr_svg(f"{base_url}/{slug}/", qr_dir / "semana.svg")
    for dia in data["dias"]:
        num = dia["numero"]
        generate_qr_svg(f"{base_url}/{slug}/#dia-{num}", qr_dir / f"dia-{num}.svg")

    rel_data = "/" + yaml_abs.relative_to(ROOT_DIR).as_posix()
    rel_qr_dir = "/" + qr_dir.relative_to(ROOT_DIR).as_posix()

    a5_pdf = BUILD_DIR / f"{slug}-a5.pdf"
    a4_pdf = BUILD_DIR / f"{slug}-a4-impressao.pdf"
    BUILD_DIR.mkdir(parents=True, exist_ok=True)

    typst.compile(
        str(TEMPLATE_PATH),
        output=str(a5_pdf),
        root=str(ROOT_DIR),
        font_paths=[str(FONTS_DIR)],
        ignore_system_fonts=True,
        sys_inputs={
            "data": rel_data,
            "qr_dir": rel_qr_dir,
        },
    )

    page_count = len(PdfReader(str(a5_pdf)).pages)
    print(f"PDF A5 compilado: {a5_pdf.relative_to(ROOT_DIR)} ({page_count} páginas)")
    if page_count != 12:
        print(
            f"AVISO: esperado 12 páginas A5 para o livreto semanal, obtido {page_count}.",
            file=sys.stderr,
        )

    plan = impose_cutstack(
        a5_pdf,
        a4_pdf,
        duplex=duplex,
        cut_marks=cut_marks,
    )
    print(f"PDF A4 impressão: {a4_pdf.relative_to(ROOT_DIR)} ({len(plan)} folhas A4 frente e verso)")
    print("Ordem de corte e empilhamento (pilha esquerda sobre pilha direita):")
    for entry in plan:
        fl, fr = entry["front"]
        bl, br = entry["back"]
        rot = " (180°)" if entry["back_rotate_180"] else ""
        print(
            f"  Folha A4 #{entry['sheet']}: Frente [{fl:>2} | {fr:>2}]  ·  Verso [{bl:>2} | {br:>2}]{rot}"
        )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Gera PDF A5 e PDF A4 cut-and-stack de uma semana."
    )
    parser.add_argument(
        "yaml_file",
        type=Path,
        help="Arquivo YAML da semana (ex: content/semana-00-teste-impressao.yaml)",
    )
    parser.add_argument(
        "--duplex",
        choices=("short", "long"),
        default="short",
        help="Modo duplex da impressora: 'short' (borda curta, padrão) ou 'long' (borda longa).",
    )
    parser.add_argument(
        "--no-cut-marks",
        action="store_true",
        help="Omite marcas centrais de corte.",
    )
    args = parser.parse_args()

    build_week(args.yaml_file, duplex=args.duplex, cut_marks=not args.no_cut_marks)


if __name__ == "__main__":
    main()
