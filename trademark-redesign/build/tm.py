"""Shared element builders for the Trademark redesign (Cornerstone / Pro 11).
Key shapes copied from the live site's own elements (cs_element_catalog / page 457)."""
import copy

SAT = "tmDisplaySatoshi"      # Global Font: Display (Satoshi)
MONO = "tmMonoMartian"        # Global Font: Mono (Martian Mono)
INTER = "H8ac4P2nc985hfvLdT"  # Global Font: Body Copy (Inter)
BLACK = "global-color:4kO36AN29UNWdaZDll"
WHITE = "global-color:lxjFZKPOaGWvUCNnIA"
INK = "global-color:wLQ1ZN7ri9aDj9unaA"
TEAL = "global-color:tmTeal"
LGREY = "global-color:tmLightGrey"
DGREY = "global-color:tmDarkGrey"

def bp(**kw):
    """Responsive values: bp(text_font_size=[xs, sm, md, None, None])"""
    return {"_bp_data4_4": kw} if kw else {}

def headline(text, tag="h2", font=SAT, size="64px", weight="400", color=INK, ls="-0.02em",
             lh="1.05", align=None, transform=None, title=None, resp=None, margin="0px 0em 0em 0em", **extra):
    e = {"_type": "headline", "_bp_base": "4_4", "text_content": text, "text_tag": tag,
         "text_font_family": font, "text_font_size": size, "text_font_weight": weight,
         "text_letter_spacing": ls, "text_line_height": lh, "text_margin": margin,
         "text_text_color": color, "_modules": []}
    if align: e["text_text_align"] = align
    if transform: e["text_text_transform"] = transform
    if title: e["title"] = title
    if resp: e.update(bp(**resp))
    e.update(extra)
    return e

def text(html, size="16px", color=INK, align=None, width=None, margin="0px 0em 0em 0em", title=None,
         resp=None, lh=None, weight="fw-normal"):
    e = {"_type": "text", "_bp_base": "4_4", "_m": {"e": 1}, "text_content": html,
         "text_font_family": INTER, "text_font_size": size, "text_font_weight": weight,
         "text_margin": margin, "text_text_color": color, "_modules": []}
    if lh: e["text_line_height"] = lh
    if align: e["text_text_align"] = align
    if width: e["text_width"] = width
    if title: e["title"] = title
    if resp: e.update(bp(**resp))
    return e

def div(children, title=None, direction="row", gap="10px", align=None, justify=None, wrap=None, **extra):
    e = {"_type": "layout-div", "_bp_base": "4_4", "_m": {"e": 1}, "layout_div_flexbox": True,
         "layout_div_flex_direction": direction, "layout_div_flex_gap": gap, "_modules": children}
    if align: e["layout_div_flex_align"] = align
    if justify: e["layout_div_flex_justify"] = justify
    if wrap is not None: e["layout_div_flex_wrap"] = wrap
    if title: e["title"] = title
    e.update(extra)
    return e

def icon(name="circle-check", color=TEAL, size="18px"):
    return {"_type": "icon", "_bp_base": "4_4", "_modules": [], "icon": name,
            "icon_color": color, "icon_color_alt": color, "icon_bg_color": "transparent",
            "icon_bg_color_alt": "transparent", "icon_border_width": "0px",
            "icon_font_size": size, "icon_width": size, "icon_height": size}

def line(width="26px", color=None):
    e = {"_type": "line", "_bp_base": "4_4", "line_base_font_size": "0.3px", "line_size": "1.5px",
         "line_width": width, "_modules": []}
    if color: e["line_color"] = color
    return e

def eyebrow(num, label, num_color=TEAL, label_color=DGREY):
    return div([
        headline(num, tag="p", size="20px", weight="400", color=num_color, ls="0em", lh="1"),
        line(),
        headline(label, tag="p", font=INTER, size="12px", weight="600", color=label_color,
                 ls="0.09em", lh="1", transform="uppercase"),
    ], title="Eyebrow", gap="14px", align="center")

def bullet(label, rest):
    return div([icon(), text(f"<p><strong>{label}</strong> — {rest}</p>", size="15px", lh="1.5")],
               title="Bullet", gap="10px", align="flex-start", wrap=False)

def button(label, href, style="dark", title=None):
    """style: dark (black fill), outline (black outline), light (white fill), ghost (white outline), teal"""
    base = {"_type": "button", "_bp_base": "4_4", "anchor_border_radius": "99px",
            "anchor_href": href, "anchor_padding": "15px 30px 15px 30px",
            "anchor_primary_font_family": INTER, "anchor_primary_font_size": "14px",
            "anchor_primary_font_weight": "600", "anchor_text_primary_content": label,
            "effects_alt": True, "effects_transform_alt": "translate(0px, -3px)", "_modules": []}
    fills = {
        "dark":    dict(bg=BLACK, bga=TEAL, tc=WHITE, tca=WHITE),
        "outline": dict(bg=BLACK + ":0", bga=BLACK, tc=BLACK, tca=WHITE, b=BLACK, ba=BLACK),
        "light":   dict(bg=WHITE, bga=TEAL, tc=BLACK, tca=WHITE),
        "ghost":   dict(bg=WHITE + ":0", bga=WHITE, tc=WHITE, tca=BLACK, b=WHITE, ba=WHITE),
        "teal":    dict(bg=TEAL, bga=BLACK, tc=WHITE, tca=WHITE),
    }[style]
    base["anchor_bg_color"] = fills["bg"]; base["anchor_bg_color_alt"] = fills["bga"]
    base["anchor_primary_text_color"] = fills["tc"]; base["anchor_primary_text_color_alt"] = fills["tca"]
    if "b" in fills:
        base["anchor_border_color"] = fills["b"]; base["anchor_border_color_alt"] = fills["ba"]
        base["anchor_border_width"] = "1px"
    if title: base["title"] = title
    return base

def buttons(*btns):
    return div(list(btns), title="Buttons", gap="10px", wrap=True,
               **bp(layout_div_flex_direction=["column", None, None, None, None]))

def image(src, height="480px", radius="20px", title=None, width="100%", resp_h=None):
    e = {"_type": "image", "_bp_base": "4_4", "image_inner_border_radius": radius,
         "image_object_fit": "cover", "image_src": f"{src}:full", "image_styled_height": height,
         "image_styled_width": width, "_modules": []}
    e.update(bp(image_styled_height=resp_h or [None, None, "300px", None, None]))
    if title: e["title"] = title
    return e

def column(children, title=None, **extra):
    e = {"_type": "layout-column", "_bp_base": "4_4", "_m": {"e": 2}, "_modules": children}
    if title: e["title"] = title
    e.update(extra)
    return e

def row(cols, layout="50% 50%", gap="64px", width="1162px", title=None, reverse=False, **extra):
    e = {"_type": "layout-row", "_bp_base": "4_4", "_m": {"e": 2}, "layout_row_gap_column": gap,
         "layout_row_layout": layout, "layout_row_width": width, "_modules": cols}
    e.update(bp(layout_row_layout=["100%", "100%", None, None, None],
                layout_row_width=[None, None, "auto", None, None]))
    if reverse: e["layout_row_reverse"] = True
    if title: e["title"] = title
    e.update(extra)
    return e

def section(rows, title, padding="128px 56px 128px 56px", resp_pad=None, **extra):
    e = {"_type": "section", "_bp_base": "4_4", "_m": {"e": 2}, "section_padding": padding,
         "section_z_index": "1", "_modules": rows, "_label": title, "title": title}
    e.update(bp(section_padding=resp_pad or [None, "64px 20px 64px 20px", "80px 32px 80px 32px", None, None]))
    e.update(extra)
    return e
