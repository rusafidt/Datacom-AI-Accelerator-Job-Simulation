from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_AUTO_SHAPE_TYPE
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt


OUTPUT = Path(__file__).resolve().parent / "Task3_OrderBot_Presentation.pptx"

BG = RGBColor(244, 239, 229)
PANEL = RGBColor(255, 250, 242)
INK = RGBColor(31, 42, 31)
MUTED = RGBColor(95, 107, 95)
ACCENT = RGBColor(30, 111, 92)
ACCENT_2 = RGBColor(239, 131, 84)
LINE = RGBColor(216, 205, 189)
ALERT = RGBColor(163, 52, 52)


def set_background(slide):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = BG


def add_header(slide, kicker, title):
    kicker_box = slide.shapes.add_textbox(Inches(0.7), Inches(0.35), Inches(4.2), Inches(0.35))
    kicker_frame = kicker_box.text_frame
    p = kicker_frame.paragraphs[0]
    run = p.add_run()
    run.text = kicker
    run.font.size = Pt(13)
    run.font.bold = True
    run.font.color.rgb = ACCENT

    title_box = slide.shapes.add_textbox(Inches(0.7), Inches(0.65), Inches(8.4), Inches(0.7))
    title_frame = title_box.text_frame
    p = title_frame.paragraphs[0]
    run = p.add_run()
    run.text = title
    run.font.size = Pt(26)
    run.font.bold = True
    run.font.color.rgb = INK


def add_panel(slide, left, top, width, height, title):
    shape = slide.shapes.add_shape(
        MSO_AUTO_SHAPE_TYPE.ROUNDED_RECTANGLE, left, top, width, height
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = PANEL
    shape.line.color.rgb = LINE

    title_box = slide.shapes.add_textbox(left + Inches(0.2), top + Inches(0.12), width - Inches(0.4), Inches(0.3))
    frame = title_box.text_frame
    p = frame.paragraphs[0]
    run = p.add_run()
    run.text = title
    run.font.size = Pt(16)
    run.font.bold = True
    run.font.color.rgb = INK
    return shape


def add_bullets(slide, left, top, width, height, bullets, color=INK, size=16):
    box = slide.shapes.add_textbox(left, top, width, height)
    frame = box.text_frame
    frame.word_wrap = True
    for idx, bullet in enumerate(bullets):
        p = frame.paragraphs[0] if idx == 0 else frame.add_paragraph()
        p.text = bullet
        p.level = 0
        p.font.size = Pt(size)
        p.font.color.rgb = color
        p.space_after = Pt(9)
    return box


def add_flowbox(slide, left, top, width, height, text, fill_rgb, font_rgb=INK):
    shape = slide.shapes.add_shape(
        MSO_AUTO_SHAPE_TYPE.ROUNDED_RECTANGLE, left, top, width, height
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_rgb
    shape.line.color.rgb = fill_rgb
    tf = shape.text_frame
    tf.clear()
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    run = p.add_run()
    run.text = text
    run.font.size = Pt(13)
    run.font.bold = True
    run.font.color.rgb = font_rgb
    return shape


def add_arrow(slide, left, top, width, height):
    arrow = slide.shapes.add_shape(MSO_AUTO_SHAPE_TYPE.DOWN_ARROW, left, top, width, height)
    arrow.fill.solid()
    arrow.fill.fore_color.rgb = LINE
    arrow.line.color.rgb = LINE
    return arrow


def slide_one(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_background(slide)
    add_header(slide, "Slide 1", "The Problem: Our Current Order Process Is a Bottleneck")

    add_panel(slide, Inches(0.65), Inches(1.45), Inches(4.25), Inches(5.5), "Current Manual Flow")
    y = Inches(1.95)
    boxes = [
        ("Sales rep emails PDF order", ACCENT_2, PANEL),
        ("Ops manually reads attachment", RGBColor(255, 234, 214), INK),
        ("Check Salesforce account status", RGBColor(234, 243, 238), INK),
        ("Check Google Sheets inventory", RGBColor(234, 243, 238), INK),
        ("Decision: approve or chase clarification", RGBColor(248, 227, 223), INK),
        ("Send 2 emails or escalate back to sales", RGBColor(255, 234, 214), INK),
    ]
    for index, (text, fill, font_color) in enumerate(boxes):
        add_flowbox(slide, Inches(1.05), y, Inches(3.45), Inches(0.48), text, fill, font_color)
        if index < len(boxes) - 1:
            add_arrow(slide, Inches(2.55), y + Inches(0.5), Inches(0.42), Inches(0.22))
        y += Inches(0.72)

    add_panel(slide, Inches(5.1), Inches(1.45), Inches(4.25), Inches(2.55), "Where The Process Breaks")
    add_bullets(
        slide,
        Inches(5.35),
        Inches(1.95),
        Inches(3.75),
        Inches(1.8),
        [
            "Manual reading and re-keying slow every order.",
            "Three systems must be checked by one person.",
            "Exception handling depends on inbox monitoring.",
            "Delays grow quickly when staff are unavailable.",
        ],
        size=15,
    )

    add_panel(slide, Inches(5.1), Inches(4.2), Inches(4.25), Inches(2.75), "Management View")
    add_bullets(
        slide,
        Inches(5.35),
        Inches(4.68),
        Inches(3.65),
        Inches(1.9),
        [
            "Orders are processed in hours, not minutes.",
            "Quality varies with queue volume and operator workload.",
            "The workflow does not scale cleanly for peak demand.",
        ],
        size=15,
    )
    return slide


def slide_two(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_background(slide)
    add_header(slide, "Slide 2", "The Solution: Introducing OrderBot")

    add_panel(slide, Inches(0.65), Inches(1.45), Inches(4.55), Inches(5.5), "OrderBot Automated Flow")
    y = Inches(1.95)
    flow = [
        ("Inbox detects new order", ACCENT, PANEL),
        ("Parse PDF into structured data", RGBColor(234, 243, 238), INK),
        ("Check Salesforce account", RGBColor(234, 243, 238), INK),
        ("Check Google Sheets inventory", RGBColor(234, 243, 238), INK),
        ("Decision engine selects success or exception path", RGBColor(255, 234, 214), INK),
        ("Send emails, log result, route exceptions", ACCENT_2, PANEL),
    ]
    for index, (text, fill, font_color) in enumerate(flow):
        add_flowbox(slide, Inches(1.05), y, Inches(3.75), Inches(0.5), text, fill, font_color)
        if index < len(flow) - 1:
            add_arrow(slide, Inches(2.72), y + Inches(0.52), Inches(0.42), Inches(0.22))
        y += Inches(0.73)

    add_panel(slide, Inches(5.4), Inches(1.45), Inches(3.95), Inches(2.35), "What OrderBot Uses")
    add_bullets(
        slide,
        Inches(5.65),
        Inches(1.92),
        Inches(3.45),
        Inches(1.5),
        [
            "Inbox API",
            "PDF extraction tool",
            "Salesforce API",
            "Google Sheets API",
            "Email sender and audit log",
        ],
        size=15,
    )

    add_panel(slide, Inches(5.4), Inches(3.98), Inches(3.95), Inches(2.97), "Business-Friendly Design")
    add_bullets(
        slide,
        Inches(5.65),
        Inches(4.45),
        Inches(3.4),
        Inches(2.1),
        [
            "Goal: process standard orders within 5 minutes at 99.5% accuracy.",
            "Always-on automation for routine approvals.",
            "Exceptions still go to people with a clear reason attached.",
            "Outcome data creates a learning loop for continuous improvement.",
        ],
        size=14,
    )
    return slide


def slide_three(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_background(slide)
    add_header(slide, "Slide 3", "Business Impact & Recommended Next Steps")

    add_panel(slide, Inches(0.65), Inches(1.45), Inches(4.0), Inches(5.45), "Expected Business Impact")
    add_bullets(
        slide,
        Inches(0.92),
        Inches(1.95),
        Inches(3.45),
        Inches(4.3),
        [
            "Reduce standard order handling time from hours to under 5 minutes.",
            "Cut manual copy-paste errors across systems.",
            "Free operations staff to focus on edge cases and customer support.",
            "Improve customer experience with faster confirmation and fulfillment handoff.",
        ],
        size=15,
    )

    add_panel(slide, Inches(4.9), Inches(1.45), Inches(4.45), Inches(2.45), "Key Risks To Manage")
    add_bullets(
        slide,
        Inches(5.15),
        Inches(1.95),
        Inches(3.9),
        Inches(1.6),
        [
            "Non-standard PDFs may parse incorrectly.",
            "API outages or stale inventory data can block decisions.",
            "Edge cases need guardrails and human review.",
        ],
        color=ALERT,
        size=15,
    )

    add_panel(slide, Inches(4.9), Inches(4.08), Inches(4.45), Inches(2.82), "Recommended Next Step")
    add_bullets(
        slide,
        Inches(5.15),
        Inches(4.52),
        Inches(3.9),
        Inches(2.0),
        [
            "Run a read-only pilot for 2 to 4 weeks.",
            "Let OrderBot read, parse, and recommend decisions without sending emails or updating records.",
            "Target: 95%+ match with human decisions before rollout.",
        ],
        size=14,
    )

    footer = slide.shapes.add_textbox(Inches(0.75), Inches(6.82), Inches(8.4), Inches(0.3))
    p = footer.text_frame.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    run = p.add_run()
    run.text = "Recommendation: approve a low-risk pilot, validate accuracy, then automate standard orders in phases."
    run.font.size = Pt(14)
    run.font.bold = True
    run.font.color.rgb = ACCENT
    return slide


def build():
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)
    slide_one(prs)
    slide_two(prs)
    slide_three(prs)
    prs.save(OUTPUT)


if __name__ == "__main__":
    build()
