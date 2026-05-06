"""PowerPoint rendering helpers."""

from __future__ import annotations

from pathlib import Path
from typing import Iterable

from .model import PresentationConfig, SlideSpec


def _import_pptx():
    try:
        from pptx import Presentation
        from pptx.dml.color import RGBColor
        from pptx.enum.shapes import MSO_SHAPE
        from pptx.enum.text import PP_ALIGN
        from pptx.util import Inches, Pt
    except ImportError as exc:  # pragma: no cover - dependency hint
        raise RuntimeError(
            "生成 PPTX 需要安装依赖：pip install -e . 或 pip install python-pptx PyYAML"
        ) from exc
    return Presentation, RGBColor, MSO_SHAPE, PP_ALIGN, Inches, Pt


def _hex_to_rgb(hex_color: str) -> tuple[int, int, int]:
    normalized = hex_color.strip().lstrip("#")
    if len(normalized) != 6:
        raise ValueError("theme_color 必须是 6 位十六进制颜色，例如 1F4E79。")
    try:
        return tuple(int(normalized[index : index + 2], 16) for index in (0, 2, 4))
    except ValueError as exc:
        raise ValueError("theme_color 只能包含 0-9、A-F 或 a-f。") from exc


def _chunks(items: list[str], size: int) -> Iterable[list[str]]:
    for index in range(0, len(items), size):
        yield items[index : index + size]


def create_presentation(config: PresentationConfig, output_path: Path) -> Path:
    """Create a PPTX file for a graduate group meeting report."""

    Presentation, RGBColor, MSO_SHAPE, PP_ALIGN, Inches, Pt = _import_pptx()
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    theme_rgb = RGBColor(*_hex_to_rgb(config.theme_color))
    white_rgb = RGBColor(255, 255, 255)
    card_rgb = RGBColor(250, 252, 255)
    border_rgb = RGBColor(221, 230, 240)
    text_rgb = RGBColor(45, 45, 45)

    _add_title_slide(prs, config, theme_rgb, white_rgb, PP_ALIGN, Inches, Pt)
    for index, slide_spec in enumerate(config.slides, start=1):
        _add_content_slide(
            prs,
            slide_spec,
            index,
            len(config.slides),
            config,
            theme_rgb,
            white_rgb,
            card_rgb,
            border_rgb,
            text_rgb,
            MSO_SHAPE,
            PP_ALIGN,
            Inches,
            Pt,
        )

    output_path.parent.mkdir(parents=True, exist_ok=True)
    prs.save(output_path)
    return output_path


def _add_title_slide(prs, config, theme_rgb, white_rgb, PP_ALIGN, Inches, Pt) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    background = slide.background.fill
    background.solid()
    background.fore_color.rgb = theme_rgb

    title_box = slide.shapes.add_textbox(
        Inches(0.9), Inches(1.65), Inches(11.6), Inches(1.2)
    )
    title_frame = title_box.text_frame
    title_frame.clear()
    title_para = title_frame.paragraphs[0]
    title_para.alignment = PP_ALIGN.CENTER
    title_run = title_para.add_run()
    title_run.text = config.title
    title_run.font.size = Pt(40)
    title_run.font.bold = True
    title_run.font.color.rgb = white_rgb

    subtitle = f"{config.project} · {config.group}"
    subtitle_box = slide.shapes.add_textbox(
        Inches(1.4), Inches(3.15), Inches(10.6), Inches(0.6)
    )
    subtitle_frame = subtitle_box.text_frame
    subtitle_frame.clear()
    subtitle_para = subtitle_frame.paragraphs[0]
    subtitle_para.alignment = PP_ALIGN.CENTER
    subtitle_run = subtitle_para.add_run()
    subtitle_run.text = subtitle
    subtitle_run.font.size = Pt(22)
    subtitle_run.font.color.rgb = white_rgb

    meta = f"{config.presenter}  |  指导老师：{config.advisor}  |  {config.date}"
    meta_box = slide.shapes.add_textbox(
        Inches(1.4), Inches(5.5), Inches(10.6), Inches(0.5)
    )
    meta_frame = meta_box.text_frame
    meta_frame.clear()
    meta_para = meta_frame.paragraphs[0]
    meta_para.alignment = PP_ALIGN.CENTER
    meta_run = meta_para.add_run()
    meta_run.text = meta
    meta_run.font.size = Pt(16)
    meta_run.font.color.rgb = white_rgb


def _add_content_slide(
    prs,
    slide_spec: SlideSpec,
    index: int,
    total: int,
    config: PresentationConfig,
    theme_rgb,
    white_rgb,
    card_rgb,
    border_rgb,
    text_rgb,
    MSO_SHAPE,
    PP_ALIGN,
    Inches,
    Pt,
) -> None:
    max_bullets_per_slide = 6
    bullets = slide_spec.bullets or ["请在配置文件中填写本页内容。"]
    bullet_pages = list(_chunks(bullets, max_bullets_per_slide))

    for page_index, page_bullets in enumerate(bullet_pages, start=1):
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        _add_header(
            slide,
            slide_spec.title,
            page_index,
            len(bullet_pages),
            theme_rgb,
            white_rgb,
            MSO_SHAPE,
            PP_ALIGN,
            Inches,
            Pt,
        )
        _add_footer(slide, index, total, config, theme_rgb, Inches, Pt)
        _add_bullets(
            slide, page_bullets, card_rgb, border_rgb, text_rgb, MSO_SHAPE, Inches, Pt
        )
        if slide_spec.speaker_notes:
            notes = slide.notes_slide.notes_text_frame
            notes.text = slide_spec.speaker_notes


def _add_header(
    slide,
    title: str,
    page_index: int,
    page_total: int,
    theme_rgb,
    white_rgb,
    MSO_SHAPE,
    PP_ALIGN,
    Inches,
    Pt,
) -> None:
    bar = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.72)
    )
    bar.fill.solid()
    bar.fill.fore_color.rgb = theme_rgb
    bar.line.fill.background()

    title_suffix = f" ({page_index}/{page_total})" if page_total > 1 else ""
    title_box = slide.shapes.add_textbox(
        Inches(0.55), Inches(0.12), Inches(12.1), Inches(0.45)
    )
    frame = title_box.text_frame
    frame.clear()
    para = frame.paragraphs[0]
    para.alignment = PP_ALIGN.LEFT
    run = para.add_run()
    run.text = f"{title}{title_suffix}"
    run.font.size = Pt(23)
    run.font.bold = True
    run.font.color.rgb = white_rgb


def _add_bullets(
    slide, bullets: list[str], card_rgb, border_rgb, text_rgb, MSO_SHAPE, Inches, Pt
) -> None:
    card = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(0.75),
        Inches(1.15),
        Inches(11.85),
        Inches(5.35),
    )
    card.fill.solid()
    card.fill.fore_color.rgb = card_rgb
    card.line.color.rgb = border_rgb

    body = slide.shapes.add_textbox(
        Inches(1.1), Inches(1.45), Inches(11.15), Inches(4.8)
    )
    frame = body.text_frame
    frame.word_wrap = True
    frame.margin_left = 0
    frame.margin_right = 0
    frame.clear()

    for bullet_index, bullet in enumerate(bullets):
        para = frame.paragraphs[0] if bullet_index == 0 else frame.add_paragraph()
        para.text = bullet
        para.level = 0
        para.font.size = Pt(22 if len(bullets) <= 4 else 19)
        para.font.color.rgb = text_rgb
        para.space_after = Pt(12)


def _add_footer(
    slide, index: int, total: int, config: PresentationConfig, theme_rgb, Inches, Pt
) -> None:
    footer = slide.shapes.add_textbox(
        Inches(0.75), Inches(6.85), Inches(11.85), Inches(0.35)
    )
    frame = footer.text_frame
    frame.clear()
    para = frame.paragraphs[0]
    run = para.add_run()
    run.text = f"{config.project} · {config.presenter} · {index}/{total}"
    run.font.size = Pt(10)
    run.font.color.rgb = theme_rgb
