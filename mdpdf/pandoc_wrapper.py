import subprocess
from pathlib import Path

def md_to_html(md_path: str) -> str:
    html_path = Path(md_path).with_suffix(".html")
    subprocess.run([
        "pandoc",
        md_path,
        "-s",
        "-o", str(html_path),
    ], check=True)
    return str(html_path)

