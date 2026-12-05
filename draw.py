#!/usr/bin/env python3
"""Render entry.png for news-image-20261204: one image summing up world news
of Friday 4 December 2026. All drawing in code (PIL), no external images.
Canvas 1024x1024, output <= 1 MiB. Written from scratch in this session."""

import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


def wrap(d, text, f, maxw):
    """Greedy word wrap to maxw pixels; returns list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=f) <= maxw or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def trunc(d, text, f, maxw):
    if d.textlength(text, font=f) <= maxw:
        return text
    while text and d.textlength(text + "...", font=f) > maxw:
        text = text[:-1]
    return text + "..."


# ---------------------------------------------------------------- data
# badge: CONFIRMED (green), REPORTED (amber), OFFICIAL (blue), CLAIM (purple)
BADGE_FILL = {
    "CONFIRMED": (27, 122, 61),
    "REPORTED": (176, 124, 16),
    "OFFICIAL": (29, 78, 216),
    "CLAIM": (107, 33, 168),
}

REGIONS = [
    ("US", "UNITED STATES", (22, 54, 92), "US"),
    ("LATAM", "LATIN AMERICA", (46, 125, 50), "LATAM"),
    ("EUROPE", "EUROPE", (106, 27, 154), "EUROPE"),
    ("RUSSIA-UKR", "RUSSIA & UKRAINE", (198, 40, 40), "RUS-UKR"),
    ("MIDEAST", "MIDDLE EAST", (230, 81, 0), "MIDEAST"),
    ("AFRICA", "AFRICA", (141, 110, 99), "AFRICA"),
    ("SOUTH ASIA", "SOUTH ASIA", (0, 137, 123), "S. ASIA"),
    ("EAST ASIA", "EAST ASIA", (21, 101, 192), "E. ASIA"),
    ("SE ASIA", "SE ASIA & OCEANIA", (173, 20, 87), "SE ASIA"),
    ("MARKETS", "MARKETS & TECH", (230, 160, 0), "MARKETS"),
    ("SPORT", "SPORT & CULTURE", (55, 71, 79), "SPORT"),
]
REGION = {r[0]: r for r in REGIONS}

# kind: hero | secondary | also
# fields counted at the end; 40 stories, 11 regions.
STORIES = [
    # ---- heroes ----
    dict(kind="hero", region="US", field="Jobs",
         head="JOBS SHOCK: AMERICA SHED 6,000 JOBS",
         body="November payrolls fell 6,000 against +90,000 expected; jobless rate dipped to 4.0%. October revised down to +144,000.",
         src="BLS / Reuters", badge="OFFICIAL", big="-6,000",
         why="WHY IT MATTERS: A jobs miss and an AI wobble on one day put the Fed hike - and the AI boom - in doubt.",
         art="jobs"),
    dict(kind="hero", region="US", field="Politics",
         head="DEMOCRATS TAKE 260TH HOUSE SEAT",
         body="Jake Johnson flipped Minnesota's 1st District after a recount, giving Democrats their largest House majority since 1990.",
         src="AP", badge="CONFIRMED", big="260",
         why="WHY IT MATTERS: The biggest Democratic House majority since 1990 redraws the post-midterm map.",
         art="seats"),
    dict(kind="hero", region="RUSSIA-UKR", field="Nuclear",
         head="BLAST KILLS 5 AT RUSSIA'S TOP NUCLEAR LAB",
         body="Five staff died in a fire at the Sarov Federal Nuclear Center; officials say radiation is normal and no threat to the public.",
         src="Reuters / BBC", badge="CONFIRMED", big="5 KILLED",
         why="WHY IT MATTERS: A deadly blast at Russia's top nuclear-weapons lab - with war raging next door.",
         art="sarov"),
    # ---- secondaries ----
    dict(kind="secondary", region="US", field="Markets",
         head="Fed hike odds hit ~95% for Dec 9",
         body="Traders price a quarter-point rise after the jobs miss.",
         src="Reuters", badge="REPORTED", big="95%", art="gauge"),
    dict(kind="secondary", region="EUROPE", field="Society",
         head="France poverty hits 20-year record",
         body="5.6m people in poverty in metropolitan France.",
         src="AP", badge="CONFIRMED", big="5.6M", art="bars"),
    dict(kind="secondary", region="AFRICA", field="Health",
         head="Congo Ebola deaths reach 6,162",
         body="Cases top 12,484 in the worst outbreak in Congo's history.",
         src="DRC ministry", badge="OFFICIAL", big="6,162", art="dots"),
    dict(kind="secondary", region="MARKETS", field="Trade",
         head="TSMC to invest extra $100bn in US",
         body="On top of $265bn already planned, at its Phoenix campus.",
         src="Reuters", badge="CONFIRMED", big="$100BN", art="chip"),
    dict(kind="secondary", region="MIDEAST", field="Conflict",
         head="Houthi strike kills Syria navy chief",
         body="Attack on a Saudi base also killed three Syrian officers.",
         src="AP", badge="CONFIRMED", big="4 KILLED", art="burst"),
    dict(kind="secondary", region="EAST ASIA", field="Diplomacy",
         head="Kim returns from first China state visit",
         body="Three-day trip to Beijing by armoured train, Dec 1-3.",
         src="Reuters / KCNA", badge="CONFIRMED", big="3 DAYS", art="train"),
    dict(kind="secondary", region="SPORT", field="Sport",
         head="South Africa crush Bangladesh by 123 runs",
         body="357/8 vs 234 in the Port Elizabeth one-dayer.",
         src="Reports", badge="CONFIRMED", big="123 RUNS", art="cricket"),
    dict(kind="secondary", region="SPORT", field="Sport",
         head="Trump beats O'Sullivan 6-4 at UK Snooker",
         body="Judd Trump reaches the semi-finals at York Barbican.",
         src="BBC", badge="CONFIRMED", big="6-4", art="balls"),
    dict(kind="secondary", region="EUROPE", field="Disinformation",
         head="Kremlin's fake Burnham-Macron transcript",
         body="London and Paris denounced the bogus call as a fake.",
         src="Politico", badge="CONFIRMED", big="FAKE", art="stamp"),
    dict(kind="secondary", region="RUSSIA-UKR", field="Conflict",
         head="Drone hits Kyiv ballet rehearsal",
         body="Dancers were mid-rehearsal as Russian strikes intensified.",
         src="NYT", badge="CONFIRMED", big="KYIV", art="stage"),
    dict(kind="secondary", region="SE ASIA", field="Law",
         head="Philippine VP testifies at impeachment trial",
         body="Sara Duterte faces a charge of unexplained wealth.",
         src="AP", badge="CONFIRMED", big="TRIAL", art="gavel"),
    dict(kind="secondary", region="SOUTH ASIA", field="Disaster",
         head="Nepal declares flood missing dead",
         body="Thousands lost in August floods can now get certificates.",
         src="AP", badge="CONFIRMED", big="1,000s", art="mountain"),
    # ---- also (numbered, one line each) ----
    dict(kind="also", region="US", field="Immigration",
         head="Judge orders Princeton ICE detainee freed",
         src="Politico", badge="CONFIRMED"),
    dict(kind="also", region="US", field="Law",
         head="California AG won't defend death penalty law",
         src="NYT", badge="CONFIRMED"),
    dict(kind="also", region="US", field="Tech",
         head="Senators grill Nvidia chief Huang over spy-link affair",
         src="Reuters", badge="CONFIRMED"),
    dict(kind="also", region="LATAM", field="Conflict",
         head="Haiti, Salvadoran troops retake gang-held power plant",
         src="Reuters", badge="CONFIRMED"),
    dict(kind="also", region="LATAM", field="Trade",
         head="Mexico's tech exports surge, central bank data show",
         src="Semafor", badge="REPORTED"),
    dict(kind="also", region="LATAM", field="Society",
         head="Cubans scavenge sunken Halima cargo ship",
         src="AP", badge="CONFIRMED"),
    dict(kind="also", region="EUROPE", field="Defence",
         head="EU releases EUR1.79bn for Ukraine defence",
         src="Reports", badge="REPORTED"),
    dict(kind="also", region="EUROPE", field="Law",
         head="Three charged over bid to enter UK arms plant",
         src="AP / BBC", badge="CONFIRMED"),
    dict(kind="also", region="EUROPE", field="Defence",
         head="Poland warns NATO short of air defences",
         src="Reuters", badge="CONFIRMED"),
    dict(kind="also", region="RUSSIA-UKR", field="Defence",
         head="Russia expands five military sites near Finland",
         src="Reuters", badge="CONFIRMED"),
    dict(kind="also", region="RUSSIA-UKR", field="Diplomacy",
         head="Rubio: Russia 'isn't serious' about peace deal",
         src="WSJ", badge="REPORTED"),
    dict(kind="also", region="MIDEAST", field="Diplomacy",
         head="Iran hosts Eurasian neighbours' summit",
         src="AP", badge="CONFIRMED"),
    dict(kind="also", region="MIDEAST", field="Conflict",
         head="Hezbollah supporters block Beirut roads",
         src="AP", badge="CONFIRMED"),
    dict(kind="also", region="MIDEAST", field="Politics",
         head="Eisenkot still working to form Israeli government",
         src="AP", badge="CONFIRMED"),
    dict(kind="also", region="MIDEAST", field="Energy",
         head="Three tankers hit mines in Hormuz strait",
         src="Iran military", badge="CLAIM"),
    dict(kind="also", region="AFRICA", field="Conflict",
         head="UAE routed arms to Sudan's RSF via Berbera, report says",
         src="Middle East Eye", badge="REPORTED"),
    dict(kind="also", region="AFRICA", field="Migration",
         head="TikTok pulls Senegal migration posts at police request",
         src="Reuters", badge="CONFIRMED"),
    dict(kind="also", region="SOUTH ASIA", field="Markets",
         head="India's Swara IPO draws bids for only 66% of shares",
         src="Reuters", badge="CONFIRMED"),
    dict(kind="also", region="SOUTH ASIA", field="Climate",
         head="Lahore smog abandons cricket final",
         src="Reports", badge="REPORTED"),
    dict(kind="also", region="EAST ASIA", field="Economy",
         head="Global chiefs back China economy at Xiamen dialogue",
         src="Xinhua", badge="CONFIRMED"),
    dict(kind="also", region="EAST ASIA", field="Tech",
         head="Daiichi Life to deploy Anthropic's Mythos cyber tool",
         src="Nikkei / Reuters", badge="REPORTED"),
    dict(kind="also", region="SE ASIA", field="Climate",
         head="Sydney bakes in first big bushfire-season heatwave",
         src="Reports", badge="REPORTED"),
    dict(kind="also", region="SE ASIA", field="Crime",
         head="Thailand mall shooting kills pregnant woman",
         src="Reports", badge="REPORTED"),
    dict(kind="also", region="MARKETS", field="Markets",
         head="Nasdaq -2.37% as Nvidia -7.8%, AMD -8.0% lead AI rout",
         src="Motley Fool", badge="CONFIRMED"),
    dict(kind="also", region="MARKETS", field="Tech",
         head="YouTube mulls opening ad sales to outside firms",
         src="The Information", badge="REPORTED"),
]

FACTS = [
    ("-6,000", "US JOBS, NOV"),
    ("260", "DEM HOUSE SEATS"),
    ("-2.37%", "NASDAQ, DEC 4"),
    ("5", "KILLED, SAROV BLAST"),
    ("6,162", "CONGO EBOLA DEATHS"),
    ("$100bn", "TSMC US PLEDGE"),
]

# map pins: (number, name, lon, lat)
PINS = [
    (1, "Washington", -77.0, 38.9),
    (2, "London", -0.1, 51.5),
    (3, "Sarov", 43.3, 54.9),
    (4, "Kyiv", 30.5, 50.4),
    (5, "Beirut", 35.5, 33.9),
    (6, "Kinshasa", 15.3, -4.3),
    (7, "Kathmandu", 85.3, 27.7),
    (8, "Taipei", 121.6, 25.0),
    (9, "Manila", 121.0, 14.6),
    (10, "Sydney", 151.2, -33.9),
]

# ---------------------------------------------------------------- checks
heroes = [s for s in STORIES if s["kind"] == "hero"]
secondaries = [s for s in STORIES if s["kind"] == "secondary"]
also = [s for s in STORIES if s["kind"] == "also"]
assert len(STORIES) == 40, len(STORIES)
assert len(heroes) == 3 and len(secondaries) == 12 and len(also) == 25
assert len(REGIONS) == 11
fields = sorted({s["field"] for s in STORIES})
assert 18 <= len(fields) <= 32, fields
region_counts = {}
for s in STORIES:
    region_counts[s["region"]] = region_counts.get(s["region"], 0) + 1
assert sum(region_counts.values()) == 40
assert set(region_counts) == {r[0] for r in REGIONS}, region_counts
for s in STORIES:
    assert s["badge"] in BADGE_FILL

# ---------------------------------------------------------------- canvas
img = Image.new("RGB", (W, H), (248, 244, 236))
d = ImageDraw.Draw(img)
INK = (20, 20, 20)
NAVY = (20, 33, 61)
RED = (198, 40, 40)
GREY = (90, 90, 90)
CARD = (255, 255, 255)
BORDER = (200, 195, 185)


def badge(d, x, y, label, size=9):
    f = font(size, True)
    tw = d.textlength(label, font=f)
    w = int(tw) + 10
    h = size + 8
    d.rounded_rectangle([x, y, x + w, y + h], radius=3, fill=BADGE_FILL[label])
    d.text((x + 5, y + 4), label, font=f, fill="white")
    return w, h


def region_chip(d, x, y, key, size=8):
    f = font(size, True)
    label = REGION[key][1]
    tw = d.textlength(label, font=f)
    w = int(tw) + 8
    h = size + 7
    d.rounded_rectangle([x, y, x + w, y + h], radius=3, fill=REGION[key][2])
    d.text((x + 4, y + 3), label, font=f, fill="white")
    return w


# ---------------------------------------------------------------- masthead
d.rectangle([0, 0, W, 74], fill=NAVY)
d.text((10, 8), "THE WORLD IN ONE IMAGE", font=font(33, True), fill="white")
d.text((10, 48), "FRIDAY, 4 DECEMBER 2026  \u00b7  WORLD NEWS IN ONE PICTURE",
       font=font(13, True), fill=(255, 214, 90))
# date check + UTC, right side
f_dc = font(12, True)
dc = "DATE CHECK: 4 DEC 2026"
tw = d.textlength(dc, font=f_dc)
bx = W - 10 - int(tw) - 16
d.rounded_rectangle([bx, 10, bx + int(tw) + 16, 34], radius=4, fill=RED)
d.text((bx + 8, 15), dc, font=f_dc, fill="white")
d.text((W - 10 - d.textlength("23:59 UTC", font=font(11, True)), 42),
       "23:59 UTC", font=font(11, True), fill=(200, 210, 230))

# ---------------------------------------------------------------- facts strip
fx, fy, fw, fh = 8, 78, 164, 28
for i, (num, lab) in enumerate(FACTS):
    x = fx + i * (fw + 5)
    d.rounded_rectangle([x, fy, x + fw, fy + fh], radius=4, fill=(255, 255, 255),
                        outline=BORDER)
    d.text((x + 8, fy + 4), num, font=font(14, True), fill=RED)
    nw = d.textlength(num, font=font(14, True))
    d.text((x + 8 + nw + 6, fy + 8), lab, font=font(8, True), fill=GREY)

# ---------------------------------------------------------------- hero art
def hero_panel(d, x, y, w, h, s):
    d.rectangle([x, y, x + w, y + h], fill=(235, 238, 244))
    art = s["art"]
    if art == "jobs":
        # bar chart: expected +90k, Oct +144k, Nov -6k
        d.text((x + 8, y + 6), "NOV PAYROLLS, THOUSANDS OF JOBS",
               font=font(8, True), fill=GREY)
        base = y + h - 62
        scale = 44.0 / 144.0
        vals = [("+90k", 90, (120, 130, 145), "EXPECTED"),
                ("+144k", 144, (31, 78, 121), "OCTOBER"),
                ("-6k", -6, RED, "NOVEMBER")]
        bw = 62
        for i, (lab, v, col, name) in enumerate(vals):
            bx0 = x + 22 + i * 100
            if v >= 0:
                d.rectangle([bx0, base - v * scale, bx0 + bw, base], fill=col)
                d.text((bx0 + 8, base - v * scale - 14), lab, font=font(10, True), fill=INK)
                d.text((bx0 + 2, base + 4), name, font=font(8, True), fill=GREY)
            else:
                d.rectangle([bx0, base, bx0 + bw, base + 10], fill=col)
                d.text((bx0 + bw + 5, base - 1), lab, font=font(10, True), fill=RED)
                d.text((bx0 + 2, base + 14), name, font=font(8, True), fill=GREY)
        d.line([x + 8, base, x + w - 8, base], fill=INK, width=1)
    elif art == "seats":
        d.text((x + 8, y + 6), "HOUSE SEATS AFTER THE RECOUNT (435)",
               font=font(8, True), fill=GREY)
        rows = [("DEMOCRATS", 260, (31, 78, 121)), ("REPUBLICANS", 175, (198, 40, 40))]
        for i, (name, v, col) in enumerate(rows):
            ry = y + 34 + i * 34
            d.text((x + 10, ry), name, font=font(10, True), fill=INK)
            barw = int((w - 150) * v / 435.0)
            d.rectangle([x + 118, ry, x + 118 + barw, ry + 18], fill=col)
            d.text((x + 122 + barw, ry + 2), str(v), font=font(11, True), fill=INK)
        d.text((x + 10, y + h - 40), "Majority line: 218", font=font(9), fill=GREY)
    elif art == "sarov":
        # facility + blast burst + radiation gauge
        d.rectangle([x + 14, y + 62, x + 110, y + h - 44], fill=(120, 125, 135))
        d.rectangle([x + 120, y + 74, x + 190, y + h - 44], fill=(150, 155, 165))
        d.polygon([(x + 14, y + 62), (x + 62, y + 34), (x + 110, y + 62)], fill=(90, 95, 105))
        for wx in (30, 62, 94, 136, 164):
            d.rectangle([x + wx, y + 78, x + wx + 12, y + 90], fill=(255, 214, 90))
        # blast starburst
        cx, cy = x + w - 62, y + 46
        import math
        pts = []
        for k in range(16):
            ang = k * math.pi / 8
            r = 34 if k % 2 == 0 else 16
            pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
        d.polygon(pts, fill=(255, 170, 0))
        d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=(255, 220, 80))
        d.text((x + 10, y + h - 40), "RADIATION: NORMAL - no leak reported",
               font=font(9, True), fill=(27, 122, 61))
    # big-number banner strip at panel bottom
    d.rectangle([x, y + h - 24, x + w, y + h], fill=REGION[s["region"]][2])
    d.text((x + 8, y + h - 21), s["big"], font=font(13, True), fill="white")
    d.text((x + w - 8 - d.textlength(s["src"], font=font(9, True)), y + h - 20),
           s["src"], font=font(9, True), fill=(230, 230, 230))


def hero_card(d, x, y, w, h, s):
    d.rounded_rectangle([x, y, x + w, y + h], radius=5, fill=CARD, outline=BORDER)
    hero_panel(d, x + 1, y + 1, w - 2, 140, s)
    bw, _ = badge(d, x + w - 92, y + 6, s["badge"], 9)
    ty = y + 150
    for ln in wrap(d, s["head"], font(15, True), w - 16)[:2]:
        d.text((x + 8, ty), ln, font=font(15, True), fill=INK)
        ty += 19
    for ln in wrap(d, s["body"], font(10), w - 16)[:2]:
        d.text((x + 8, ty), ln, font=font(10), fill=(50, 50, 50))
        ty += 13
    for ln in wrap(d, s["why"], font(10, True), w - 16)[:2]:
        d.text((x + 8, y + h - 30 if False else ty + 2), ln, font=font(10, True), fill=RED)
        ty += 13


for i, s in enumerate(heroes):
    hero_card(d, 8 + i * 336, 110, 328, 262, s)

# ---------------------------------------------------------------- secondary art
def motif(d, x, y, w, h, art):
    if art == "gauge":
        d.arc([x + w // 2 - 34, y + 6, x + w // 2 + 34, y + 74], 180, 360,
              fill="white", width=6)
        d.line([x + w // 2, y + 40, x + w // 2 + 26, y + 18], fill=(255, 214, 90), width=3)
        d.ellipse([x + w // 2 - 4, y + 36, x + w // 2 + 4, y + 44], fill="white")
    elif art == "bars":
        for i, v in enumerate([30, 55, 80]):
            d.rectangle([x + 10 + i * 21, y + h - 8 - v // 2, x + 26 + i * 21, y + h - 8],
                        fill=(255, 255, 255))
    elif art == "dots":
        import random
        rnd = random.Random(4)
        for _ in range(14):
            px = x + rnd.randint(6, w - 12)
            py = y + rnd.randint(6, h - 12)
            r = rnd.randint(2, 5)
            d.ellipse([px - r, py - r, px + r, py + r], fill=(255, 120, 120))
    elif art == "chip":
        d.rectangle([x + w // 2 - 26, y + 8, x + w // 2 + 26, y + h - 8],
                    outline="white", width=2)
        for k in range(4):
            d.line([x + w // 2 - 34, y + 12 + k * 8, x + w // 2 - 26, y + 12 + k * 8],
                   fill="white", width=2)
            d.line([x + w // 2 + 26, y + 12 + k * 8, x + w // 2 + 34, y + 12 + k * 8],
                   fill="white", width=2)
        d.text((x + w // 2 - 8, y + 12), "AI", font=font(11, True), fill="white")
    elif art == "burst":
        import math
        cx, cy = x + w // 2, y + h // 2
        pts = []
        for k in range(16):
            ang = k * math.pi / 8
            r = 20 if k % 2 == 0 else 9
            pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
        d.polygon(pts, fill=(255, 220, 80))
    elif art == "train":
        d.rectangle([x + 8, y + 12, x + w - 8, y + h - 12], fill=(255, 255, 255))
        for wx in (16, 34, 52):
            d.rectangle([x + wx, y + 16, x + wx + 12, y + 24], fill=(31, 78, 121))
        for wx in (14, 34, 54):
            d.ellipse([x + wx, y + h - 14, x + wx + 8, y + h - 6], fill=INK)
    elif art == "cricket":
        d.ellipse([x + w - 30, y + 8, x + w - 16, y + 22], fill=(255, 255, 255))
        d.line([x + 14, y + h - 10, x + w - 24, y + 12], fill="white", width=3)
        d.rectangle([x + 10, y + h - 16, x + 16, y + h - 6], fill=(255, 214, 90))
    elif art == "balls":
        cols = [(255, 0, 0), (255, 220, 0), (0, 120, 0), (0, 0, 0), (150, 0, 200)]
        for i, c in enumerate(cols):
            cx = x + 12 + i * 13
            d.ellipse([cx - 6, y + h // 2 - 6, cx + 6, y + h // 2 + 6], fill=c,
                      outline="white")
    elif art == "stamp":
        # document with a red X across it (the banner below already says FAKE)
        d.rectangle([x + 14, y + 6, x + 58, y + h - 6], fill=(255, 255, 255))
        for ly in (12, 20, 28):
            d.line([x + 20, y + ly, x + 52, y + ly], fill=(120, 120, 120), width=1)
        d.line([x + 14, y + 6, x + 58, y + h - 6], fill=RED, width=3)
        d.line([x + 58, y + 6, x + 14, y + h - 6], fill=RED, width=3)
    elif art == "stage":
        d.rectangle([x + 10, y + 6, x + 34, y + h - 6], fill=(255, 120, 120))
        d.rectangle([x + w - 34, y + 6, x + w - 10, y + h - 6], fill=(255, 120, 120))
        d.ellipse([x + w // 2 - 7, y + 6, x + w // 2 + 7, y + 20], fill=(255, 214, 90))
    elif art == "gavel":
        # gavel head (horizontal) + diagonal handle + base block
        d.rectangle([x + 12, y + 8, x + 58, y + 18], fill="white")
        d.line([x + 35, y + 18, x + 52, y + h - 8], fill="white", width=4)
        d.rectangle([x + 14, y + h - 12, x + 58, y + h - 7], fill="white")
    elif art == "mountain":
        d.polygon([(x + 8, y + h - 6), (x + w // 3, y + 6), (x + 2 * w // 3, y + h - 6)],
                  fill=(255, 255, 255))
        d.polygon([(x + w // 3, y + h - 6), (x + 2 * w // 3, y + 6), (x + w - 8, y + h - 6)],
                  fill=(220, 230, 240))


def secondary_card(d, x, y, w, h, s):
    d.rounded_rectangle([x, y, x + w, y + h], radius=4, fill=CARD, outline=BORDER)
    ph = 42
    d.rectangle([x + 1, y + 1, x + w - 1, y + ph], fill=REGION[s["region"]][2])
    motif(d, x + 1, y + 1, 74, ph, s["art"])
    # big number/banner: shrink font until it fits between motif and badge
    bf = 16
    while bf > 9 and d.textlength(s["big"], font=font(bf, True)) > 86:
        bf -= 1
    d.text((x + 80, y + 12), s["big"], font=font(bf, True), fill="white")
    badge(d, x + w - 78, y + 4, s["badge"], 7)
    ty = y + ph + 4
    for ln in wrap(d, s["head"], font(10, True), w - 12)[:2]:
        d.text((x + 6, ty), ln, font=font(10, True), fill=INK)
        ty += 12
    d.text((x + 6, y + h - 12), s["src"], font=font(8), fill=GREY)


for i, s in enumerate(secondaries):
    cx = 8 + (i % 4) * 254
    cy = 378 + (i // 4) * 96
    secondary_card(d, cx, cy, 246, 90, s)

# ---------------------------------------------------------------- ALSO
d.text((8, 666), "ALSO TODAY \u2014 THE REST OF THE DAY IN BRIEF",
       font=font(12, True), fill=INK)
d.line([330, 674, 1016, 674], fill=BORDER, width=1)
also_sorted = sorted(also, key=lambda s: [r[0] for r in REGIONS].index(s["region"]))
ROW_H = 12.6
for i, s in enumerate(also_sorted):
    col = 0 if i < 13 else 1
    row = i if col == 0 else i - 13
    x0 = 8 if col == 0 else 516
    y0 = 686 + row * ROW_H
    # numbered chip coloured by region
    fnum = font(8, True)
    num = str(i + 1)
    cw = 16
    d.rounded_rectangle([x0, y0, x0 + cw, y0 + 11], radius=3, fill=REGION[s["region"]][2])
    d.text((x0 + (cw - d.textlength(num, font=fnum)) / 2, y0 + 1), num,
           font=fnum, fill="white")
    # badge at right edge of column
    fb = font(7, True)
    bw = d.textlength(s["badge"], font=fb) + 4
    d.text((x0 + 500 - bw, y0 + 1), s["badge"], font=fb,
           fill=BADGE_FILL[s["badge"]])
    # headline + source, truncated to fit before badge
    fhead = font(9, True)
    fsrc = font(8)
    head = s["head"]
    src = " - " + s["src"]
    avail = 500 - cw - 6 - bw - 6 - d.textlength(src, font=fsrc)
    head = trunc(d, head, fhead, avail)
    d.text((x0 + cw + 6, y0 + 1), head, font=fhead, fill=INK)
    hx = x0 + cw + 6 + d.textlength(head, font=fhead)
    d.text((hx, y0 + 2), src, font=fsrc, fill=GREY)

# ---------------------------------------------------------------- region bar
d.text((8, 856), "STORIES BY REGION \u2014 40 STORIES, 11 REGIONS",
       font=font(11, True), fill=INK)
bar_x, bar_y, bar_w, bar_h = 8, 874, 1008, 26
# proportional widths, integer, assert exact total
raw = [region_counts[r[0]] / 40.0 * bar_w for r in REGIONS]
widths = [int(v) for v in raw]
widths[-1] += bar_w - sum(widths)
assert sum(widths) == bar_w, sum(widths)
assert sum(region_counts.values()) == 40
xx = bar_x
for (key, label, col, short), wd in zip(REGIONS, widths):
    d.rectangle([xx, bar_y, xx + wd - 1, bar_y + bar_h], fill=col)
    lab = "%s %d" % (short, region_counts[key])
    f = font(8, True)
    tw = d.textlength(lab, font=f)
    if tw <= wd - 4:
        d.text((xx + (wd - tw) / 2, bar_y + 8), lab, font=f,
               fill="white" if key != "MARKETS" else INK)
    xx += wd

# ---------------------------------------------------------------- map + legend + sources
my0, my1 = 906, 996
d.rounded_rectangle([8, my0, 1016, my1], radius=4, fill=(255, 255, 255),
                    outline=BORDER)
# map box
mx0, mx1, myy0, myy1 = 12, 468, 910, 992
d.rectangle([mx0, myy0, mx1, myy1], fill=(214, 231, 245))
d.text((mx0 + 4, myy0 + 2), "WHERE IT HAPPENED", font=font(8, True), fill=GREY)


def lonlat(lon, lat):
    x = mx0 + (lon + 180.0) / 360.0 * (mx1 - mx0)
    y = myy0 + (78.0 - lat) / 136.0 * (myy1 - myy0)
    return x, y


NA = [(-168, 65), (-155, 71), (-140, 70), (-130, 71), (-125, 60), (-124, 49),
      (-120, 34), (-114, 29), (-110, 24), (-105, 20), (-97, 16), (-92, 15),
      (-86, 12), (-83, 9), (-80, 8), (-77, 7), (-79, 9), (-82, 10), (-85, 11),
      (-87, 13), (-88, 15), (-90, 14), (-91, 19), (-93, 19), (-96, 19),
      (-97, 26), (-93, 30), (-89, 30), (-84, 30), (-81, 25), (-80, 32),
      (-76, 35), (-74, 40), (-70, 42), (-68, 45), (-66, 45), (-60, 47),
      (-55, 52), (-60, 55), (-65, 60), (-68, 58), (-78, 62), (-85, 66),
      (-92, 66), (-95, 69), (-110, 68), (-125, 70), (-140, 70), (-155, 71),
      (-165, 68), (-168, 65)]
SA = [(-80, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12), (-72, -18),
      (-70, -23), (-70, -30), (-72, -37), (-73, -44), (-74, -50), (-70, -54),
      (-66, -55), (-65, -50), (-62, -45), (-57, -40), (-52, -33), (-48, -28),
      (-41, -23), (-39, -17), (-35, -9), (-35, -6), (-40, -3), (-44, -2),
      (-50, 0), (-52, 4), (-55, 6), (-60, 8), (-62, 10), (-68, 11), (-72, 12),
      (-75, 10), (-77, 8), (-80, 9)]
EURASIA = [(-10, 36), (-9, 43), (-2, 44), (-1, 46), (-4, 48), (-1, 50), (2, 51),
           (4, 53), (8, 55), (8, 57), (10, 59), (6, 60), (5, 62), (10, 64),
           (14, 67), (18, 69), (24, 71), (30, 70), (35, 68), (40, 68), (45, 68),
           (50, 69), (55, 68), (60, 69), (68, 72), (75, 73), (85, 74), (95, 76),
           (105, 77), (110, 74), (115, 73), (120, 73), (130, 72), (140, 72),
           (150, 70), (158, 69), (162, 66), (170, 66), (178, 65), (178, 62),
           (170, 60), (162, 58), (158, 52), (156, 50), (150, 59), (142, 55),
           (142, 50), (140, 45), (138, 40), (135, 35), (130, 33), (127, 35),
           (122, 38), (120, 32), (122, 28), (118, 25), (110, 20), (108, 18),
           (105, 10), (103, 7), (100, 8), (98, 12), (97, 16), (94, 17), (92, 21),
           (89, 22), (86, 20), (82, 17), (80, 13), (77, 8), (75, 12), (72, 20),
           (70, 22), (66, 25), (62, 25), (58, 26), (56, 27), (52, 26), (50, 29),
           (48, 30), (44, 29), (42, 25), (40, 22), (39, 21), (35, 29), (34, 31),
           (36, 36), (33, 36), (30, 36), (27, 37), (26, 38), (23, 36), (22, 37),
           (19, 40), (16, 40), (12, 44), (8, 44), (3, 43), (0, 40), (-2, 37),
           (-6, 36), (-10, 36)]
AFRICA = [(-6, 35), (0, 36), (10, 37), (11, 34), (15, 32), (20, 32), (25, 32),
          (30, 31), (32, 31), (35, 28), (37, 22), (39, 18), (40, 15), (43, 12),
          (46, 11), (51, 12), (51, 10), (48, 5), (46, 0), (42, -2), (40, -5),
          (40, -10), (39, -15), (36, -20), (35, -25), (33, -28), (28, -33),
          (20, -35), (17, -32), (15, -27), (13, -20), (12, -15), (13, -10),
          (12, -5), (9, -1), (9, 4), (4, 6), (-2, 5), (-8, 5), (-13, 8),
          (-17, 12), (-17, 15), (-16, 20), (-15, 25), (-13, 28), (-10, 31),
          (-6, 35)]
AUSTRALIA = [(114, -22), (114, -30), (115, -35), (118, -35), (124, -33),
             (129, -32), (132, -32), (135, -35), (138, -35), (140, -38),
             (145, -38), (150, -37), (153, -32), (153, -27), (150, -23),
             (146, -19), (142, -15), (142, -11), (140, -17), (136, -15),
             (135, -12), (132, -11), (130, -13), (126, -14), (122, -17),
             (118, -20), (114, -22)]
LAND = (143, 176, 140)
for poly in (NA, SA, EURASIA, AFRICA, AUSTRALIA):
    d.polygon([lonlat(lo, la) for lo, la in poly], fill=LAND, outline=(110, 140, 110))
# island blobs: UK, Taiwan, Luzon, Honshu
for lo, la, rx, ry in [(-1.5, 52.5, 4, 7), (121.5, 23.5, 2, 5), (121.0, 16.0, 3, 7),
                       (139.0, 37.0, 3, 8)]:
    cx, cy = lonlat(lo, la)
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=LAND, outline=(110, 140, 110))
# pins
for num, name, lo, la in PINS:
    px, py = lonlat(lo, la)
    d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=RED, outline="white", width=1)
    f = font(8, True)
    tw = d.textlength(str(num), font=f)
    d.text((px - tw / 2, py - 6), str(num), font=f, fill="white")

# pin legend
lx = 478
d.text((lx, 910), "MAP PINS", font=font(9, True), fill=INK)
for i, (num, name, lo, la) in enumerate(PINS):
    col = i // 5
    row = i % 5
    x = lx + col * 108
    y = 926 + row * 13
    d.ellipse([x, y, x + 11, y + 11], fill=RED)
    f = font(8, True)
    tw = d.textlength(str(num), font=f)
    d.text((x + (11 - tw) / 2, y + 1), str(num), font=f, fill="white")
    d.text((x + 15, y + 1), name, font=font(9), fill=INK)

# sources box
sx = 700
d.text((sx, 910), "SOURCES & METHOD", font=font(9, True), fill=INK)
method = ("Every story was first reported on 4 Dec 2026. Sources: AP, Reuters, BBC, "
          "NYT, WSJ, Politico, Axios, Semafor, Xinhua, Nikkei, The Information, "
          "CDC, BLS. Badges: CONFIRMED = multiple outlets; REPORTED = single "
          "report; OFFICIAL = authority statement; CLAIM = one party's claim.")
for j, ln in enumerate(wrap(d, method, font(8), 1016 - sx - 8)):
    d.text((sx, 924 + j * 11), ln, font=font(8), fill=(60, 60, 60))

# ---------------------------------------------------------------- footer
d.text((8, 1002),
       "40 STORIES  \u00b7  11 REGIONS  \u00b7  21 FIELDS  \u00b7  ALL EVENTS 4 DECEMBER 2026  \u00b7  DRAWN IN CODE - NO PHOTOS",
       font=font(9, True), fill=GREY)

img.save(OUT, optimize=True)
size = os.path.getsize(OUT)
print("stories=%d regions=%d fields=%d (%s)" % (len(STORIES), len(REGIONS), len(fields), ", ".join(fields)))
print("region_counts=%s" % region_counts)
print("entry.png bytes=%d (limit 1048576) size=%s" % (size, img.size))
assert img.size == (1024, 1024)
assert size <= 1048576, size
print("OK", OUT)
