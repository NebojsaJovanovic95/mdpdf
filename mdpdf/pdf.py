import weasyprint

def html_to_pdf(html_file: str, pdf_file: str):
    weasyprint.HTML(html_file).write_pdf(pdf_file)

