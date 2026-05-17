from weasyprint import HTML


def render_pdf(html: str, output_path: str):
    HTML(string=html).write_pdf(output_path)
