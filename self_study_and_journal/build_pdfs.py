"""Render Mermaid and build the Vietnamese Markdown notes with pdfLaTeX."""

from pathlib import Path
import os
import re
import shutil
import subprocess
import struct
import tempfile

ROOT = Path(__file__).resolve().parent
pandoc = shutil.which("pandoc")
pdflatex = shutil.which("pdflatex")
mmdc = shutil.which("mmdc")
if not all((pandoc, pdflatex, mmdc)):
    raise SystemExit(
        "Add pandoc, pdflatex and mmdc to PATH before building."
    )

with tempfile.TemporaryDirectory() as temporary:
    temp = Path(temporary)
    for source in sorted(ROOT.rglob("*.md")):
        print(source.relative_to(ROOT), flush=True)
        markdown = source.read_text(encoding="utf-8")
        if source.parent.name == "03_design_patterns":
            markdown = markdown.replace(
                "## Ví dụ và unit test", "\\newpage\n\n## Ví dụ và unit test"
            )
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
                "geometry:margin=18mm",
                "-V",
                "fontsize=10pt",
                "--syntax-highlighting=none",
            ],
            check=True,
            cwd=source.parent,
        )
