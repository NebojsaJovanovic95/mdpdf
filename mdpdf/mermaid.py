import subprocess
from pathlib import Path
import tempfile
import re

MERMAID_BLOCK = re.compile(r"```mermaid\n(.*?)```", re.DOTALL)

def render_mermaid_blocks(md_path: str) -> str:
    """Detect mermaid code blocks, render to SVG, replace in HTML/MD"""
    md_content = Path(md_path).read_text()
    svg_dir = tempfile.mkdtemp()

    def replace_block(match):
        code = match.group(1)
        with tempfile.NamedTemporaryFile(mode="w", suffix=".mmd", delete=False) as f:
            f.write(code)
            mmd_file = f.name
        svg_file = str(Path(svg_dir) / f"diagram_{hash(code)}.svg")
        subprocess.run(["mmdc", "-i", mmd_file, "-o", svg_file], check=True)
        return f'<img src="{svg_file}" />'

    new_md = MERMAID_BLOCK.sub(replace_block, md_content)
    temp_file = Path(svg_dir) / "md_with_svgs.md"
    temp_file.write_text(new_md)
    return str(temp_file)

