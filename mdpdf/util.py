import shutil
import sys

def check_dependencies():
    if shutil.which("pandoc") is None:
        print("❌ Pandoc not found. Install it first: https://pandoc.org/installing.html")
        sys.exit(1)
    if shutil.which("mmdc") is None:
        print("⚠ Mermaid CLI not found. Diagrams will fail if used. Install via npm install -g @mermaid-js/mermaid-cli")

