"""Assemble the versioned HTML Report editor and PPT controls into a report."""
import re
from pathlib import Path


PPT_TEMPLATE = Path(__file__).resolve().parents[1] / "assets/template/html-report-ppt-base.html"


def inline_shared_editor(html: str, template: Path) -> str:
    source = template.parent / "shared"
    css = (source / "report-editor.css").read_text(encoding="utf-8")
    js = (source / "report-editor.js").read_text(encoding="utf-8")
    return html.replace(
        '<link rel="stylesheet" href="shared/report-editor.css">',
        f'<style data-inline-asset="shared/report-editor.css">\n{css}\n</style>',
    ).replace(
        '<script src="shared/report-editor.js" defer></script>',
        f'<script data-inline-asset="shared/report-editor.js">\n{js}\n</script>',
    )


def configure_export_controls(html: str, delivery: dict) -> str:
    """Apply explicitly declared formats and preserve the template defaults."""
    formats = dict(delivery)
    if "png" not in formats and "images" in formats:
        formats["png"] = formats["images"]

    def configure(match: re.Match) -> str:
        button, name = match[0], match[1]
        if name not in formats:
            return button
        button = re.sub(r'\s+hidden(?=\s|>)', '', button)
        return button if formats[name] else f'{button[:-1]} hidden>'

    return re.sub(
        r'<div class="export-actions">.*?</div>',
        lambda actions: re.sub(
            r'<button\b[^>]*\bdata-export-format="(html|png|pdf|pptx)"[^>]*>',
            configure,
            actions[0],
        ),
        html,
        count=1,
        flags=re.S,
    )


def compose_ppt_shell(html: str, delivery: dict) -> str:
    """Fill the PPT shell slots in a downstream report template."""
    canonical = PPT_TEMPLATE.read_text(encoding="utf-8")
    controls = canonical.split("<!-- report-ppt-controls:start -->", 1)[1].split("<!-- report-ppt-controls:end -->", 1)[0]
    style = re.search(r'<style data-report-ppt-shell>.*?</style>', canonical, re.S)
    script = re.search(r'<script data-report-ppt-runtime>.*?</script>', canonical, re.S)
    if not style or not script:
        raise ValueError("The HTML Report template is missing shared PPT shell assets.")
    for slot, content in {
        "styles": '<link rel="stylesheet" href="shared/report-editor.css">\n' + style[0],
        "editor": '<script src="shared/report-editor.js" defer></script>',
        "controls": controls.strip(),
        "runtime": script[0],
    }.items():
        marker = f"<!-- report-ppt-{slot} -->"
        if html.count(marker) != 1:
            raise ValueError(f"The report template must contain one {marker} slot.")
        html = html.replace(marker, content, 1)
    return configure_export_controls(inline_shared_editor(html, PPT_TEMPLATE), delivery)
