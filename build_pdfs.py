"""Render Mermaid and build the Vietnamese Markdown notes with pdfLaTeX."""

from pathlib import Path
import os
import re
import shutil
import subprocess
import struct
import tempfile
import sys
import argparse

ROOT = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--reuse-images", action="store_true")
parser.add_argument("documents", nargs="*", help="Markdown paths relative to the repository root")
options = parser.parse_args()
pandoc = shutil.which("pandoc")
pdflatex = shutil.which("pdflatex")
mmdc = shutil.which("mmdc")
if not all((pandoc, pdflatex)):
    raise SystemExit(
        "Add pandoc and pdflatex to PATH before building."
    )

with tempfile.TemporaryDirectory() as temporary:
    temp = Path(temporary)
    header = temp / "layout.tex"
    header.write_text(
        r"\makeatletter\def\verbatim@font{\normalfont\ttfamily\footnotesize}\makeatother"
        "\n" + r"\emergencystretch=2em\setlength{\parskip}{3pt}"
        "\n" + r"\usepackage{titlesec}"
        "\n" + r"\usepackage{float}\floatplacement{figure}{H}"
        "\n" + r"\titlespacing*{\section}{0pt}{8pt}{4pt}"
        "\n" + r"\titlespacing*{\subsection}{0pt}{6pt}{3pt}", encoding="utf-8"
    )
    sources = (
        [ROOT / name for name in options.documents]
        if options.documents
        else [ROOT / "README.md"] + sorted(ROOT.glob("0[1-7]_*/**/*.md"))
    )
    for source in sources:
        if "practice" in source.relative_to(ROOT).parts:
            continue
        print(source.relative_to(ROOT), flush=True)
        markdown = source.read_text(encoding="utf-8")
        counter = 0

        def render(match):
            global counter
            counter += 1
            diagram = temp / "diagram.mmd"
            diagram.write_text(match.group(1), encoding="utf-8")
            image = (
                source.parent
                / "hinh_minh_hoa"
                / f"{source.stem}_{counter}.png"
            )
            image.parent.mkdir(exist_ok=True)
            args = [
                mmdc,
                "-i",
                str(diagram),
                "-o",
                str(image),
                "-b",
                "white",
                "-s",
                "2",
            ]
            config = os.environ.get("MERMAID_PUPPETEER_CONFIG")
            if config:
                args.extend(["-p", config])
            if not options.reuse_images or not image.exists():
                if not mmdc:
                    raise SystemExit("Install Mermaid CLI (mmdc) to render a new diagram, or reuse existing images.")
                subprocess.run(args, check=True, shell=os.name == "nt")
            with image.open("rb") as png:
                png.seek(16)
                width, height = struct.unpack(">II", png.read(8))
            width_mm = min(150.0, 55.0 * width / height)
            return f"![Sơ đồ Mermaid]({image.as_posix()}){{width={width_mm:.1f}mm}}"

        markdown = re.sub(
            r"```mermaid\n(.*?)```", render, markdown, flags=re.S
        )
        converted = temp / "document.md"
        converted.write_text(markdown, encoding="utf-8")
        subprocess.run(
            [
                pandoc,
                str(converted),
                "-o",
                str(source.with_suffix(".pdf")),
                "--pdf-engine",
                pdflatex,
                "--pdf-engine-opt=--enable-installer",
                "--resource-path",
                str(source.parent),
                "-V",
                "fontenc=T5",
                "-V",
                "lang=vi",
                "-V",
                "geometry:margin=16mm",
                "-V",
                "fontsize=10pt",
                "-V", "papersize=a4",
                "--syntax-highlighting=none",
                "--include-in-header", str(header),
            ],
            check=True,
            cwd=source.parent,
        )
