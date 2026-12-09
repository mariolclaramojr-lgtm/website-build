"""Home page redesign (Homepage.png). Reads the cloned Home tree (for the sermon video), writes the new one.
Usage: python3 home.py in.json out.json"""
import json, sys, copy
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from tm import *

src = json.load(open(sys.argv[1]))
src = src['tree'] if isinstance(src, dict) else src
video = copy.deepcopy(src[0]['_modules'][0]['_modules'][0]['_modules'][0])  # existing YouTube embed
video["title"] = "Sermon Video"

def pill(label, color=INK, title="Pill"):
    """Small outlined label (START HERE / ENDURING FAITH)."""
    return div([headline(label, tag="p", font=INTER, size="12px", weight="600", color=color,
                         ls="0.08em", lh="1", transform="uppercase")],
               title=title, layout_div_padding="9px 16px 9px 16px", layout_div_border_width="1px",
               layout_div_border_color=color, layout_div_border_color_alt=color,
               layout_div_border_radius="99px", layout_div_flex_align="center")

def small_btn(label, href, style="teal"):
    b = button(label, href, style)
    b.update({"anchor_padding": "10px 18px 10px 18px", "anchor_primary_font_size": "12px",
              "anchor_primary_letter_spacing": "0.06em", "anchor_primary_text_transform": "uppercase"})
    return b

def caps(b):
    b.update({"anchor_primary_letter_spacing": "0.06em", "anchor_primary_text_transform": "uppercase"})
    return b

def card(img, title_txt, body, btn, dark=False, width="300px"):
    fg = WHITE if dark else INK
    body_c = "rgba(255,255,255,0.75)" if dark else DGREY
    inner = div([headline(title_txt, tag="h3", size="28px", color=fg, lh="1.1"),
                 text(f"<p>{body}</p>", size="15px", lh="1.55", color=body_c),
                 div([btn], title="Button", layout_div_margin="auto 0px 0px 0px")],
                title="Card Text", direction="column", gap="12px", align="flex-start",
                layout_div_padding="24px 24px 28px 24px", **{"class": "tm-card__body"})
    return div([image(img, height="220px", radius="0px", title="Photo", resp_h=[None, None, None, None, None]),
                inner],
               title=f"Card · {title_txt}", direction="column", gap="0px",
               layout_div_bg_color=(BLACK if dark else WHITE), layout_div_border_radius="20px",
               layout_div_width=width,
               **{"class": "tm-card"})

def step_card(img, title_txt, body, btn):
    """Next Steps card (design: narrow white card, near-square photo, medium title, small copy)."""
    inner = div([headline(title_txt, tag="h3", size="24px", weight="500", color=INK, lh="1.15"),
                 text(f"<p>{body}</p>", size="13px", lh="1.5", color=DGREY),
                 div([btn], title="Button", layout_div_margin="auto 0px 0px 0px")],
                title="Card Text", direction="column", gap="10px", align="flex-start",
                layout_div_padding="22px 22px 26px 22px", **{"class": "tm-card__body"})
    return div([image(img, height="270px", radius="0px", title="Photo", resp_h=[None, None, None, None, None]),
                inner],
               title=f"Card · {title_txt}", direction="column", gap="0px",
               layout_div_bg_color=WHITE, layout_div_border_radius="24px", layout_div_width="270px",
               **{"class": "tm-card"})

def step_btn(label, href):
    b = small_btn(label, href)
    b.update({"anchor_padding": "8px 14px 8px 14px", "anchor_primary_font_size": "11px"})
    return b

tree = []

# ---------- 1. Hero ----------
tree.append(section([row([column([
    headline("Loving, Serving, and Leading people to a fulfilling life in Jesus.", tag="h1", size="80px",
             color=WHITE, ls="-0.03em", lh="1.0", align="center",
             resp={"text_font_size": [None, "44px", "60px", None, None]}),
    text("<p>At Trademark, we believe that every person who walks through our doors should have the opportunity "
         "to experience Jesus, find community, become a disciple, and help build the Church.</p>",
         size="17px", lh="1.6", color="rgba(255,255,255,0.85)", align="center", width="620px",
         resp={"text_width": [None, None, "auto", None, None]}),
    caps(button("About Us", "/about", "teal")),
], title="Text", layout_column_flexbox=True, layout_column_flex_direction="column",
   layout_column_flex_align="center", layout_column_flex_gap="28px")],
    layout="100%", width="980px", title="Content")],
    "1. Hero", padding="200px 56px 160px 56px",
    resp_pad=[None, "140px 20px 96px 20px", "160px 32px 120px 32px", None, None],
    section_bg_advanced=True, bg_lower_type="image", bg_lower_image="957:full",
    bg_lower_image_size="cover", bg_lower_image_position="center", bg_lower_image_repeat="no-repeat",
    bg_upper_type="color", bg_upper_color="rgba(0, 0, 0, 0.55)"))

# ---------- 2. Marquee ----------
ICON = "https://rrtrademark.wpenginepowered.com/wp-content/uploads/2026/12/tm-icon-logo.png"
item = f'<span>Every Sunday is a celebration</span><img src="{ICON}" alt="" width="34" height="34">'
sets = "".join(f'<span class="tm-marquee__set"{"" if i == 0 else " aria-hidden=\"true\""}>{item * 3}</span>'
               for i in range(4))
marquee_html = ('<div class="tm-marquee" role="marquee" aria-label="Every Sunday is a celebration">'
                f'<div class="tm-marquee__track">{sets}</div></div>')
tree.append(section([row([column([{"_type": "raw-content", "_bp_base": "4_4", "raw_content": marquee_html,
                                   "title": "Marquee (styles in page CSS)", "_modules": []}])],
                         layout="100%", width="100%", gap="0px", title="Content",
                         layout_row_max_width="none")],
                    "2. Marquee", padding="0px 0px 0px 0px", resp_pad=[None, None, None, None, None],
                    section_bg_color=BLACK))

# ---------- 3. Latest message ----------
sermon_txt = column([
    headline("Sunday, September 13", tag="p", font=INTER, size="13px", weight="600", color=TEAL,
             ls="0.08em", lh="1", transform="uppercase"),
    headline("Because He is faithful, we endure", resp={"text_font_size": [None, "38px", "48px", None, None]},
             size="56px"),
    pill("Enduring Faith"),
    text("<p>A faith that stands firm through doubt, difficulty, and every season in between.</p>",
         size="16px", lh="1.6", color=DGREY, width="440px", resp={"text_width": [None, None, "auto", None, None]}),
    buttons(caps(button("Watch Full Service", "https://www.youtube.com/@trademarkfw", "dark")),
            caps(button("New Here?", "/new-here", "outline"))),
], title="Text", layout_column_flexbox=True, layout_column_flex_direction="column",
   layout_column_flex_align="flex-start", layout_column_flex_justify="center", layout_column_flex_gap="18px")
tree.append(section([row([column([video], title="Video"),  # no flexbox: a flex column collapses the iframe
                          sermon_txt], layout="55% 45%", title="Content")],
                    "3. Latest Message"))

# ---------- 4. Next steps ----------
steps = [  # copy from Homepage.png
    (959, "Membership", "Membership is about becoming an active part of the church. Trademark is a place where you can belong, serve, and grow in maturity as a follower of Christ.", "Learn More", "/next-steps/#membership"),
    (960, "Join a Group", "From the very start, the Church has lived this way of life, and Trademark Groups are designed to help you connect and grow spiritually.", "Find a Group", "/next-steps/#groups"),
    (961, "Water Baptism", "When you surrender your life to Jesus, the Bible calls your first step to be baptized — a public declaration of your salvation.", "Sign Up", "/next-steps/#baptism"),
    (962, "Start Serving", "Trademark Teams are the heart of our church. Join us and start making an impact with your time and talents!", "Join a Team", "/next-steps/#serve"),
    (963, "Start Giving", "We believe generosity is an act of worship. As we give, we express gratitude for all God has given us and take part in what He’s doing through Trademark Church.", "Give", "/give"),
]
tree.append(section([
    row([column([
        pill("Start Here"),
        headline("Take Your Next Step", align="center", weight="500", resp={"text_font_size": [None, "40px", "52px", None, None]}),
        text("<p>Whether you're looking to make Trademark your church home, find community, take a step in faith, "
             "serve others, or grow in generosity, there's a next step for you. Wherever you are in your journey, "
             "we'd love to help you take it.</p>", size="16px", lh="1.6", color=DGREY, align="center",
             width="640px", resp={"text_width": [None, None, "auto", None, None]}),
    ], title="Intro", layout_column_flexbox=True, layout_column_flex_direction="column",
       layout_column_flex_align="center", layout_column_flex_gap="18px")], layout="100%", title="Intro"),
    # full-bleed strip, centred on load by page JS (cards cut off at both edges, as in the design)
    row([column([div([step_card(i, t, b, step_btn(l, h)) for i, t, b, l, h in steps],
                      title="Card Scroller", gap="32px", wrap=False, align="stretch",
                      **{"class": "tm-scroller"})], title="Cards")],
        layout="100%", width="1162px", title="Cards", layout_row_margin="56px auto 0px auto"),
], "4. Next Steps", section_bg_color=LGREY))

# ---------- 5. Visit ----------
vis_left = column([headline("Looking to visit us?", color=WHITE, resp={"text_font_size": [None, "40px", "52px", None, None]})],
                  title="Heading", layout_column_flexbox=True, layout_column_flex_justify="center",
                  layout_column_flex_direction="column", **{"class": "tm-visit-left"})
vis_right = column([
    headline("Sundays: 8:30, 10:00 & 11:30am", tag="p", size="28px", color=WHITE, lh="1.2"),
    text("<p>7101 Trail Lake Dr. Fort Worth, TX &nbsp;|&nbsp; Free parking, no RSVP required</p>",
         size="15px", color="rgba(255,255,255,0.8)"),
    div([caps(button("Plan Your Visit", "/new-here", "teal"))], title="Button", layout_div_margin="8px 0px 0px 0px"),
], title="Details", layout_column_flexbox=True, layout_column_flex_direction="column",
   layout_column_flex_gap="12px", layout_column_flex_justify="center")
tree.append(section([row([vis_left, vis_right], layout="45% 55%", title="Content",
                         **{"class": "tm-visit-row"})], "5. Plan Your Visit",
                    section_bg_advanced=True, bg_lower_type="image", bg_lower_image="964:full",
                    bg_lower_image_size="cover", bg_lower_image_position="center", bg_lower_image_repeat="no-repeat",
                    bg_upper_type="color", bg_upper_color="rgba(40, 40, 40, 0.72)"))

# ---------- 6. Next Gen ----------
gen = [
    (965, "TM Kids", "Clean, safe and genuinely fun. Kids learn about Jesus every Sunday, birth through 6th grade.", "Explore Trademark Kids", "/kids"),
    (966, "TM Youth", "Students in 6th–12th grade, Wednesdays 6:30–8:30pm. Come as you are and bring a friend.", "Pre-register a Student", "/youth"),
    (967, "Young Adults", "Ages 18–32. Find friends, grow in faith and do life together in this season.", "Sign Up to Stay Connected", "/young-adults"),
]
tree.append(section([
    row([column([
        headline("Next Gen Ministries", align="center", resp={"text_font_size": [None, "40px", "52px", None, None]}),
        text("<p>From the nursery to young adults, every age has a place at Trademark to learn about Jesus, "
             "build real friendships and grow in faith.</p>", size="16px", lh="1.6", color=DGREY,
             align="center", width="600px", resp={"text_width": [None, None, "auto", None, None]}),
    ], title="Intro", layout_column_flexbox=True, layout_column_flex_direction="column",
       layout_column_flex_align="center", layout_column_flex_gap="18px")], layout="100%", title="Intro"),
    row([column([div([card(i, t, b, small_btn(l, h, "light"), dark=True, width="auto") for i, t, b, l, h in gen],
                      title="Cards", gap="24px", wrap=False, align="stretch", **{"class": "tm-gen-cards"})],
                title="Cards")], layout="100%", title="Cards", layout_row_margin="56px auto 0px auto"),
], "6. Next Gen Ministries"))

# ---------- 7. Español ----------
tree.append(section([row([
    column([image(968, height="520px", title="Photo")], title="Photo"),
    column([
        headline("Trademark Español", resp={"text_font_size": [None, "40px", "52px", None, None]}),
        headline("Lanzamiento el Domingo de Pascua del 2027", tag="p", font=INTER, size="13px", weight="600",
                 color=TEAL, ls="0.08em", lh="1.3", transform="uppercase"),
        text("<p>En Marzo del 2027, comenzaremos a reunirnos como Trademark Español con el deseo de ver a más personas "
             "de habla hispana en Fort Worth conocer a Jesús, encontrar una comunidad donde pueden crecer en su fe y "
             "convertirse en discípulos. Queremos construir una iglesia donde tú y tu familia puedan sentirse en casa "
             "y crecer juntos.</p>", size="16px", lh="1.6", color=DGREY),
        div([caps(button("Únete a nuestro equipo", "mailto:hello@trademark.church", "teal"))], title="Button",
            layout_div_margin="8px 0px 0px 0px"),
    ], title="Text", layout_column_flexbox=True, layout_column_flex_direction="column",
       layout_column_flex_justify="center", layout_column_flex_gap="16px"),
], title="Content")], "7. Trademark Español", section_bg_color=LGREY))

for s in tree:
    s.pop("id", None)
json.dump(tree, open(sys.argv[2], "w"), ensure_ascii=False, indent=1)
print("sections:", [s["title"] for s in tree])
