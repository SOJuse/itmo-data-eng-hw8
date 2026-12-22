"""Сборка PDF из HTML ноутбука через Edge в headless-режиме (Windows)

py report/build.py report/DZ8_Larkin.html
"""
import os
import subprocess
import sys
from pathlib import Path

EDGE = os.environ.get("EDGE", r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")


def main():
    html = Path(sys.argv[1]).resolve()
    pdf = html.with_suffix(".pdf")
    # в HTML из nbconvert длинные строки кода и вывода уходят за край страницы при печати
    page = html.read_text(encoding="utf-8")
    wrap = "<style>pre, .jp-OutputArea-output pre {white-space: pre-wrap !important; word-break: break-word;}</style>"
    if wrap not in page:
        html.write_text(page.replace("</head>", wrap + "</head>", 1), encoding="utf-8")
    subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={pdf}", html.as_uri()], check=True, timeout=120)
    print(f"{pdf}: {pdf.stat().st_size / 1024:.0f} KiB")


if __name__ == "__main__":
    main()

