"""Build DAP_AN.pdf at the repository root using pdfLaTeX."""

from pathlib import Path
import argparse
import json
import shutil
import subprocess
import tempfile

PRACTICE = Path(__file__).resolve().parents[1]
REPOSITORY = PRACTICE.parents[1]


def escape_tex(text: str) -> str:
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


def build(pdflatex: str) -> None:
    catalog = json.loads((PRACTICE / "dap_an/exercises.json").read_text(encoding="utf-8"))
    with tempfile.TemporaryDirectory(prefix="pattern-answers-") as temporary:
        work = Path(temporary)
        document = [r"""\documentclass[11pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[T5]{fontenc}
\usepackage{lmodern,fancyvrb,xcolor,fancyhdr}
\usepackage[left=19mm,right=19mm,top=20mm,bottom=20mm,headheight=14pt]{geometry}
\definecolor{ink}{HTML}{163C4A}
\definecolor{accent}{HTML}{007B73}
\usepackage[unicode,colorlinks=true,linkcolor=accent,urlcolor=accent,pdftitle={Dap an: 30 bai Design Patterns},pdfauthor={ChuTungDuongg}]{hyperref}
\pagestyle{fancy}\fancyhf{}
\fancyhead[L]{\sffamily\color{accent}DESIGN PATTERNS / PYTHON}
\fancyhead[R]{\sffamily Đáp án tham khảo}
\fancyfoot[L]{\sffamily Đối chiếu sau khi tự làm bài}
\fancyfoot[R]{\thepage}
\setlength\parindent{0pt}\setlength\parskip{5pt}
\setlength\emergencystretch{2em}
\color{ink}\raggedright
\begin{document}
{\sffamily\Huge\bfseries Đáp án Design Patterns\par}
\bigskip{\sffamily\LARGE 30 bài điền chỗ trống bằng Python\par}
\bigskip
Bản này dùng chung thứ tự bài, tên tình huống và mã ô B1, B2... với đề in. Mỗi trang nêu phần cần điền, output mong đợi và điểm cần hiểu. Một đoạn code khác vẫn có thể đúng nếu giữ hợp đồng, quan hệ của pattern và hành vi yêu cầu.
\par\textbf{Cách đối chiếu}
\begin{enumerate}
\item Làm bài trên giấy trước khi mở đáp án.
\item So sánh từng ô; chú ý thụt lề, self, kiểu trả về và lời gọi đối tượng.
\item Trace output và giải thích vai trò của từng lớp.
\item Nếu kết quả khác, tìm nguyên nhân trước khi sửa theo đáp án.
\end{enumerate}
\textbf{Mã đầy đủ}\par
Các lời giải chạy được nằm trong thư mục dap\_an của bộ practice. PDF chỉ tập trung vào những ô còn thiếu để dễ đối chiếu khi ôn trên giấy.
\bigskip\par\textbf{Danh mục}\par
"""
        ]
        for group in sorted({item["group"] for item in catalog}):
            pattern = group.split("_", 1)[1].replace("_", " ").title()
            names = "; ".join(item["title"] for item in catalog if item["group"] == group)
            document.append(r"\textbf{" + escape_tex(pattern) + "}: " + escape_tex(names) + r"\par")

        for index, exercise in enumerate(catalog, 1):
            pattern = exercise["group"].split("_", 1)[1].replace("_", " ").title()
            document.extend([
                r"\clearpage\phantomsection\pdfbookmark[1]{"
                + escape_tex(f"{index:02}. {pattern}: {exercise['title']}")
                + "}{answer" + str(index) + "}",
                r"{\sffamily\color{accent}\large\bfseries Bài "
                + str(index).zfill(2) + " / " + escape_tex(pattern) + r"\par}",
                r"{\sffamily\Large\bfseries " + escape_tex(exercise["title"]) + r"\par}",
                escape_tex(exercise["goal"]) + r"\par",
                r"\textbf{File đề:} \texttt{" + escape_tex(exercise["id"] + ".py") + r"}\par",
            ])
            for slot, answer in exercise["answers"].items():
                snippet = work / f"answer-{index:02}-{slot}.txt"
                snippet.write_text(answer + "\n", encoding="utf-8")
                document.extend([
                    r"\textbf{" + escape_tex(slot) + r"}\par",
                    r"\VerbatimInput[fontsize=\small,frame=single,framesep=4pt]{"
                    + snippet.as_posix() + "}",
                ])
            output = work / f"output-{index:02}.txt"
            output.write_text(exercise["expected"], encoding="utf-8")
            document.extend([
                r"\textbf{Output mong đợi}",
                r"\VerbatimInput[fontsize=\small,frame=single,framesep=4pt]{"
                + output.as_posix() + "}",
                r"\textbf{Điểm cần hiểu:} " + escape_tex(exercise["hint"]),
            ])

        document.append(r"\end{document}")
        source = work / "DAP_AN.tex"
        source.write_text("\n".join(document), encoding="utf-8")
        for _ in range(2):
            result = subprocess.run(
                [pdflatex, "-interaction=nonstopmode", "-halt-on-error", source.name],
                cwd=work, capture_output=True,
            )
            if result.returncode:
                raise SystemExit(result.stdout.decode("utf-8", errors="replace")[-6000:])
        target = REPOSITORY / "DAP_AN.pdf"
        shutil.copy2(work / "DAP_AN.pdf", target)
        print(f"Built {target} with pdfLaTeX.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pdflatex", default=shutil.which("pdflatex"))
    args = parser.parse_args()
    if not args.pdflatex:
        parser.error("Provide --pdflatex with the path to pdfLaTeX.")
    build(args.pdflatex)
