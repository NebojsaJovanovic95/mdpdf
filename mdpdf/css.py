from pathlib import Path

def inline_css(html_file: str) -> str:
    content = Path(html_file).read_text()

    # Look for <style> blocks already in Markdown
    # Optionally, add default styles
    default_css = """
    @page { size: A4; margin: 1in; }
    body { font-family: Inter, sans-serif; }
    .pagebreak { break-after: page; }
    """
    if "<head>" in content:
        content = content.replace("<head>", f"<head><style>{default_css}</style>")
    else:
        content = f"<style>{default_css}</style>\n{content}"

    temp_file = Path(html_file).with_name("inlined_" + Path(html_file).name)
    temp_file.write_text(content)
    return str(temp_file)

