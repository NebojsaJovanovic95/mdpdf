import click
from mdpdf.mermaid import render_mermaid_blocks
from mdpdf.pandoc_wrapper import md_to_html
from mdpdf.pdf import html_to_pdf
from mdpdf.css import inline_css
from mdpdf.utils import check_dependencies

@click.command()
@click.argument("input_md", type=click.Path(exists=True))
@click.option("-o", "--output", default="output.pdf", help="Output PDF file")
@click.option("--mermaid", is_flag=True, help="Render Mermaid diagrams")
def main(input_md, output, mermaid):
    """mdpdf: convert Markdown to PDF with CSS & Mermaid support"""
    check_dependencies()

    html_file = input_md
    if mermaid:
        html_file = render_mermaid_blocks(input_md)

    html_file = md_to_html(html_file)

    html_file = inline_css(html_file)

    html_to_pdf(html_file, output)

    print(f"✅ PDF generated at {output}")
