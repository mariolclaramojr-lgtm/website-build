"""Ministries page redesign (Sub-Page.png). Reads the cloned tree, writes the new one."""
import json, sys, copy
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from tm import *

src = json.load(open(sys.argv[1]))['tree']
hero = copy.deepcopy(src[0])

# ---------- 1. Hero ----------
hero.update({"bg_lower_image": "953:full", "bg_lower_image_position": "center 30%",
             "bg_upper_color": "rgba(0, 0, 0, 0.55)", "section_padding": "120px 20px 96px 20px",
             "_label": "1. Hero", "title": "1. Hero"})
hrow = hero["_modules"][0]; hrow["title"] = "Content"
left, right = hrow["_modules"]
left["title"] = "Text"; right["title"] = "Quick Facts"
bc, h1, lede = left["_modules"]
bc.update({"breadcrumbs_links_color": "rgba(255,255,255,0.6)", "breadcrumbs_links_color_alt": WHITE,
           "breadcrumbs_text_color": "rgba(255,255,255,0.6)", "breadcrumbs_delimiter_color": "rgba(255,255,255,0.6)"})
h1.update({"text_content": "Get Connected", "text_font_family": SAT, "text_font_weight": "400",
           "text_font_size": "96px", "text_letter_spacing": "-0.03em", "text_line_height": "0.95",
           "text_text_color": WHITE})
h1.pop("text_text_transform", None)
h1["_bp_data4_4"] = {"text_font_size": [None, "52px", "72px", None, None], "text_text_align": [None, None, "left", None, None]}
lede.update({"text_content": "<p>Explore our Next Gen ministries and other ways on how to get plugged-in!</p>",
             "text_text_color": "rgba(255,255,255,0.85)", "text_font_size": "17px", "text_width": "460px"})
for card in right["_modules"]:
    card.update({"layout_div_bg_color": "rgba(234, 234, 234, 0.92)", "layout_div_border_width": "0px",
                 "layout_div_border_radius": "14px", "title": "Fact Card"})
    lab, val = card["_modules"]
    lab.update({"text_font_size": "12px", "text_text_color": INK})
    val["text_text_color"] = DGREY
right["_modules"][0]["_modules"][1]["text_content"] = "<p>Every Sunday Service</p>"
right["_modules"][1]["_modules"][1]["text_content"] = "<p>Wednesdays 6:30–8:30pm</p>"

# ---------- feature sections ----------
def feature(num, label, h2, body, bullets, btns, img, title, img_left):
    txt = column([eyebrow(num, label),
                  headline(h2, resp={"text_font_size": [None, "40px", "52px", None, None]}, margin="6px 0em 0em 0em"),
                  text(body, size="16px", lh="1.6", width="460px", margin="4px 0em 6px 0em",
                       resp={"text_width": [None, None, "auto", None, None]}),
                  div([bullet(*b) for b in bullets], title="Bullets", direction="column", gap="12px",
                      layout_div_margin="0px 0px 12px 0px"),
                  buttons(*btns)],
                 title="Text", layout_column_flexbox=True, layout_column_flex_gap="14px",
                 layout_column_flex_justify="center")
    pic = column([image(img, title="Photo")], title="Photo", layout_column_flexbox=True,
                 layout_column_flex_align="center", layout_column_flex_justify="center")
    cols = [pic, txt] if img_left else [txt, pic]
    # on phones the photo goes on top in both cases
    r = row(cols, title="Content", reverse=False)
    if not img_left:
        r = row([pic, txt], title="Content", reverse=True)
    return section([r], title)

kids = feature("01", "Kids · Birth – 6th grade", "Trademark Kids",
    "<p>Trademark Kids is an age-appropriate experience where kids learn about Jesus, build relationships, have fun, and grow in their faith.</p>",
    [("Every Service", "8:30, 10:00 and 11:30am on Sundays"), ("Two age groups", "Preschool and elementary")],
    [button("Explore Trademark Kids", "/kids", "dark"), button("Pre-register your child", "/new-here/#coming", "outline")],
    954, "2. 01 Kids", img_left=False)
kids["id"] = "kids"; kids["class"] = "kids"

youth = feature("02", "Youth · 6th – 12th grade", "Trademark Youth",
    "<p>A community of artists, creators, athletes, and world changers in 6th–12th grade, coming together to love, serve, and lead others toward a fulfilling life in Jesus.</p>",
    [("Wednesdays", "6:30 to 8:00pm, doors open right at 6:30"), ("Small groups", "split by grade every week")],
    [button("Explore Trademark Youth", "/youth", "dark"), button("Pre-register your student", "/new-here/#coming", "outline")],
    956, "3. 02 Youth", img_left=True)
youth["id"] = "youth"; youth["class"] = "youth"

groups = feature("03", "Groups · All ages", "Groups",
    "<p>Groups are where meaningful relationships are built, faith is deepened, and life is shared. From activity and social groups to prayer, serving, and discipleship groups focused on practicing the way of Jesus, there's something for everyone.</p>",
    [("Three Group Seasons", "Spring, Summer, and Fall"),
     ("Groups for Every Season of Life", "Men, women, couples, young adults, moms and kiddos, and more."),
     ("Find Community &amp; Grow in Faith", "Build relationships and take meaningful steps in your journey with Jesus.")],
    [button("Find your Group", "/next-steps/#groups", "dark"), button("Ask a question", "mailto:hello@trademark.church", "outline")],
    955, "4. 03 Groups", img_left=False)
groups["id"] = "groups"; groups["class"] = "groups"

# ---------- CTA ----------
cta = copy.deepcopy(src[5])
cta.update({"_label": "5. Not Sure Where You Fit (CTA)", "title": "5. Not Sure Where You Fit (CTA)",
            "section_padding": "64px 20px 120px 20px"})
for k in ["bg_lower_image", "bg_upper_color", "bg_upper_type", "effects_type_mask",
          "effects_mask_linear_inner_stop_begin", "effects_mask_linear_inner_stop_end", "effects_mask_linear_outer_stop_end"]:
    cta.pop(k, None)
cta["section_bg_advanced"] = False
crow = cta["_modules"][0]; crow["title"] = "Content"; crow["layout_row_width"] = "960px"; crow["layout_row_margin"] = "0px auto 0px auto"
ccol = crow["_modules"][0]; ccol["title"] = "Box"; ccol["layout_column_border_radius"] = "20px"
ch, ct, cb = ccol["_modules"]
ch.update({"text_font_family": SAT, "text_font_weight": "400", "text_font_size": "56px",
           "text_letter_spacing": "-0.02em", "text_line_height": "1.05", "text_width": "640px"})
ch.pop("text_text_transform", None)
ch["_bp_data4_4"] = {"text_font_size": [None, "36px", "48px", None, None], "text_width": ["300px", "auto", "auto", None, None]}
ct["text_content"] = "<p>Tell us a little about your season and we will point you at the one or two things worth trying first.</p>"
ct["text_text_color"] = "rgba(255,255,255,0.65)"; ct["text_width"] = "460px"; ct["text_margin"] = "6px 0em 14px 0em"
cb["title"] = "Buttons"
b1, b2 = cb["_modules"]
b1.update(button("Contact Us", "mailto:hello@trademark.church", "light")); b1["anchor_padding"] = "15px 44px 15px 44px"
b2.update(button("Plan Your Visit", "/new-here", "ghost")); b2["anchor_padding"] = "15px 44px 15px 44px"

tree = [hero, kids, youth, groups, cta]
# Elements copied from the old page carry "google:inter"; point them at the global Body font instead.
tree = json.loads(json.dumps(tree, ensure_ascii=False).replace('"google:inter"', '"%s"' % INTER))
json.dump(tree, open(sys.argv[2], "w"), ensure_ascii=False, separators=(",", ":"))
print(len(json.dumps(tree, ensure_ascii=False, separators=(",", ":"))))
