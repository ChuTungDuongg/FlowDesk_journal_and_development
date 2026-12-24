"""Build the paper exercises with pdfLaTeX, keeping answers out of the PDF."""

from pathlib import Path
import argparse
import json
import re
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--pdflatex", default=shutil.which("pdflatex"))
args = parser.parse_args()
if not args.pdflatex:
    raise SystemExit("Provide --pdflatex with the path to pdfLaTeX.")
catalog = json.loads((ROOT / "dap_an/exercises.json").read_text(encoding="utf-8"))


def tex(text: str) -> str:
    replacements = {
        "\\": r"\textbackslash{}",
        "&": r"\&",
        "%": r"\%",
        "$": r"\$",
        "#": r"\#",
        "_": r"\_",
        "{": r"\{",
        "}": r"\}",
        "~": r"\textasciitilde{}",
        "^": r"\textasciicircum{}",
    }
    return "".join(replacements.get(char, char) for char in text)


with tempfile.TemporaryDirectory(prefix="pattern-paper-") as temporary:
    work = Path(temporary)
    document = [
        r"""\documentclass[10pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[T5]{fontenc}
\usepackage{lmodern,fancyvrb,xcolor,fancyhdr}
\usepackage[left=17mm,right=17mm,top=18mm,bottom=18mm,headheight=14pt]{geometry}
\definecolor{ink}{HTML}{163C4A}
\definecolor{accent}{HTML}{007B73}
\usepackage[unicode,colorlinks=true,linkcolor=accent,urlcolor=accent,pdftitle={Luyen code giay: 30 bai Design Patterns},pdfauthor={ChuTungDuongg}]{hyperref}
\pagestyle{fancy}\fancyhf{}
\fancyhead[L]{\sffamily\color{accent}DESIGN PATTERNS / PYTHON}
\fancyhead[R]{\sffamily Luyện điền chỗ trống}
\fancyfoot[L]{\sffamily Viết tay trước, chạy code sau}
\fancyfoot[R]{\thepage}
\setlength\parindent{0pt}\setlength\parskip{4pt}
\setlength\emergencystretch{2em}
\color{ink}\raggedright
\begin{document}
{\sffamily\Huge\bfseries Luyện Design Patterns\par}
\bigskip{\sffamily\LARGE 30 bài điền chỗ trống bằng Python\par}
\bigskip
Mỗi pattern có ba tình huống. Các ô B1, B2, B3... tương ứng một biểu thức hoặc một dòng lệnh. Viết phần còn thiếu trên giấy, sau đó gõ lại để kiểm output. Đề này không chứa đáp án.
\par\textbf{Họ và tên:}\ \hrulefill\quad\textbf{Ngày:}\ \hrulefill
\bigskip
\textbf{Một vòng luyện tập}
\begin{enumerate}
\item Đọc tình huống, xác định vai trò và vẽ quan hệ giữa các lớp.
\item Điền code, theo dõi self và trace output bằng tay.
\item Giải thích vì sao dùng pattern, nêu phần phải đổi khi có yêu cầu mới.
\item Chạy thử, xem gợi ý khi cần và chỉ mở đáp án sau khi tự làm.
\end{enumerate}
\textbf{Danh mục}\par
"""
    ]
    for group in sorted({item["group"] for item in catalog}):
        name = group.split("_", 1)[1].replace("_", " ").title()
        titles = "; ".join(item["title"] for item in catalog if item["group"] == group)
        document.append(r"\textbf{" + tex(name) + "}: " + tex(titles) + r"\par")
    document.append(
        r"\bigskip\textbf{Các cặp cần phân biệt:} Strategy và State; Factory Method và Abstract Factory; Adapter và Facade; Decorator và kế thừa."
    )
    for index, exercise in enumerate(catalog, 1):
        lines = []
        for line in exercise["template"].splitlines():
            slots = re.findall(r"<<<(B\d+)>>>", line)
            line = re.sub(r"<<<B\d+>>>", "__________", line)
            if slots:
                line += "  # " + ", ".join(slots)
            lines.append(line)
        code = work / f"code-{index:02}.txt"
        output = work / f"output-{index:02}.txt"
        code.write_text("\n".join(lines) + "\n", encoding="utf-8")
        output.write_text(exercise["expected"], encoding="utf-8")
        pattern = exercise["group"].split("_", 1)[1].replace("_", " ").title()
        document.extend(
            [
                r"\clearpage\phantomsection\pdfbookmark[1]{"
                + tex(f"{index:02}. {pattern}: {exercise['title']}")
                + "}{ex"
                + str(index)
                + "}",
                r"{\sffamily\color{accent}\large\bfseries Bài "
                + str(index).zfill(2)
                + " / "
                + tex(pattern)
                + r"\par}",
                r"{\sffamily\Large\bfseries " + tex(exercise["title"]) + r"\par}",
                tex(exercise["goal"]),
                r"\VerbatimInput[fontsize=\fontsize{8.1}{8.9}\selectfont,baselinestretch=1,frame=single,framesep=4pt]{"
                + code.as_posix()
                + "}",
                r"\textbf{Output mong đợi}",
                r"\VerbatimInput[fontsize=\small,frame=single]{" + output.as_posix() + "}",
                r"\textbf{Tự kiểm:} Điền đủ ô? Đúng vai trò? Đúng quan hệ? Trace được output?",
            ]
        )
    document.append(r"\end{document}")
    source = work / "de_in.tex"
    source.write_text("\n".join(document), encoding="utf-8")
    for _ in range(2):
        run = subprocess.run(
            [args.pdflatex, "-interaction=nonstopmode", "-halt-on-error", source.name],
            cwd=work,
            capture_output=True,
        )
        if run.returncode:
            print(run.stdout.decode("utf-8", errors="replace")[-6000:])
            raise SystemExit(run.returncode)
    shutil.copy2(work / "de_in.pdf", ROOT / "de_in.pdf")
    print(f"Built {ROOT / 'de_in.pdf'} with pdfLaTeX.")
