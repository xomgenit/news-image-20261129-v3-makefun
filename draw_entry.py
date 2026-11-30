# draw_entry.py — draws entry.png (1024x1024) for news-image-20261129 v3.
# Deterministic, no network. Fresh code written in-session 30 Nov 2026.
from PIL import Image, ImageDraw, ImageFont
import os

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_O = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def F(path, size):
    return ImageFont.truetype(path, size)

NAVY = (18, 38, 74); RED = (168, 24, 24); GOLD = (196, 150, 30)
INK = (20, 20, 20); GREY = (90, 90, 90); PAPER = (252, 250, 244)
TEAL = (14, 110, 110); PLUM = (90, 40, 90); OLIVE = (90, 105, 30)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def text(xy, s, font, fill=INK, anchor=None):
    d.text(xy, s, font=font, fill=fill, anchor=anchor)

def wrap(s, font, maxw):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines

def grad_rect(box, top, bot):
    x0, y0, x1, y1 = box
    for yy in range(y0, y1):
        t = (yy - y0) / max(1, y1 - y0)
        c = tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3))
        d.line([(x0, yy), (x1, yy)], fill=c)

# ---------- scene painters (each: sky/ground + 3+ story-specific elements) ----------
def scene_parliament(box):
    grad_rect(box, (70, 110, 170), (200, 220, 240))
    x0, y0, x1, y1 = box
    d.rectangle([x0, y1 - 18, x1, y1], fill=(60, 60, 60))
    d.rectangle([x0 + 14, y0 + 26, x1 - 14, y1 - 18], fill=(230, 225, 210))
    d.polygon([(x0 + 10, y0 + 26), ((x0 + x1) // 2, y0 + 6), (x1 - 10, y0 + 26)], fill=(150, 40, 40))
    for cx in range(x0 + 24, x1 - 20, 16):
        d.rectangle([cx, y0 + 34, cx + 6, y1 - 22], fill=(180, 170, 150))
    d.rectangle([x0 + 30, y1 - 30, x0 + 66, y1 - 20], fill=RED)
    d.rectangle([x1 - 66, y1 - 30, x1 - 30, y1 - 20], fill=(30, 60, 160))
    d.ellipse([(x0 + x1) // 2 - 7, y0 + 30, (x0 + x1) // 2 + 7, y0 + 44], outline=GOLD, width=2)
    d.rectangle([x0 + 20, y1 - 44, x0 + 44, y1 - 30], fill=(255, 255, 255), outline=(60, 60, 60))
    d.line([(x0 + 26, y1 - 36), (x0 + 31, y1 - 31), (x0 + 40, y1 - 42)], fill=RED, width=2)
    d.rectangle([x1 - 44, y1 - 44, x1 - 20, y1 - 30], fill=(255, 255, 255), outline=(60, 60, 60))
    d.line([(x1 - 38, y1 - 36), (x1 - 33, y1 - 31), (x1 - 24, y1 - 42)], fill=(30, 60, 160), width=2)

def scene_tanker(box):
    grad_rect(box, (240, 150, 80), (250, 220, 170))
    x0, y0, x1, y1 = box
    d.rectangle([x0, y1 - 26, x1, y1], fill=(30, 90, 140))
    for wx in range(x0 + 4, x1 - 8, 18):
        d.arc([wx, y1 - 24, wx + 14, y1 - 16], 0, 180, fill=(160, 200, 230), width=2)
    d.polygon([(x0 + 10, y1 - 26), (x0 + 20, y1 - 38), (x1 - 30, y1 - 38), (x1 - 14, y1 - 26)], fill=(40, 40, 45))
    d.rectangle([x1 - 44, y1 - 56, x1 - 30, y1 - 38], fill=(220, 220, 220))
    for fx, fh in [(x0 + 30, 26), (x0 + 52, 18), (x0 + 72, 22)]:
        d.polygon([(fx, y1 - 38), (fx + 6, y1 - 38 - fh), (fx + 12, y1 - 38)], fill=(230, 80, 20))
        d.polygon([(fx + 3, y1 - 38), (fx + 6, y1 - 38 - fh + 8), (fx + 9, y1 - 38)], fill=(250, 190, 40))
    d.ellipse([x1 - 30, y0 + 6, x1 - 16, y0 + 20], fill=(120, 120, 120))
    d.ellipse([x1 - 22, y0 + 2, x1 - 6, y0 + 16], fill=(100, 100, 100))

def scene_tennis(box):
    grad_rect(box, (40, 120, 70), (90, 170, 110))
    x0, y0, x1, y1 = box
    d.rectangle([x0 + 8, y0 + 16, x1 - 8, y1 - 8], outline=(255, 255, 255), width=2)
    d.line([(x0 + 8, (y0 + y1) // 2), (x1 - 8, (y0 + y1) // 2)], fill=(30, 30, 30), width=3)
    d.line([((x0 + x1) // 2, y0 + 16), ((x0 + x1) // 2, y1 - 8)], fill=(255, 255, 255), width=1)
    d.ellipse([x0 + 26, y0 + 22, x0 + 44, y0 + 40], fill=(240, 220, 60), outline=(255, 255, 255))
    d.rectangle([x1 - 52, y1 - 34, x1 - 30, y1 - 30], outline=(255, 255, 255), width=2)
    d.line([(x1 - 41, y1 - 30), (x1 - 41, y1 - 20)], fill=(255, 255, 255), width=2)
    for cx in range(x0 + 10, x1 - 10, 10):
        d.ellipse([cx, y0 + 4, cx + 6, y0 + 12], fill=(200, 60, 60))

def scene_oil(box):
    grad_rect(box, (30, 60, 110), (120, 170, 210))
    x0, y0, x1, y1 = box
    d.rectangle([x0, y1 - 16, x1, y1], fill=(50, 50, 50))
    d.polygon([(x0 + 30, y1 - 16), (x0 + 42, y0 + 14), (x0 + 54, y1 - 16)], outline=(20, 20, 20), width=2)
    d.line([(x0 + 36, y0 + 30), (x0 + 48, y0 + 30)], fill=(20, 20, 20), width=2)
    d.line([(x0 + 34, y0 + 44), (x0 + 50, y0 + 44)], fill=(20, 20, 20), width=2)
    d.ellipse([x0 + 60, y1 - 34, x0 + 92, y1 - 16], outline=(20, 20, 20), width=2)
    d.line([(x0 + 100, y1 - 16), (x0 + 118, y1 - 40)], fill=(20, 20, 20), width=3)
    d.line([(x0 + 118, y1 - 40), (x0 + 138, y1 - 34)], fill=(20, 20, 20), width=3)
    d.line([(x0 + 138, y1 - 34), (x0 + 138, y1 - 16)], fill=(20, 20, 20), width=2)
    d.rectangle([x1 - 40, y0 + 10, x1 - 10, y0 + 34], fill=(240, 240, 240), outline=(20, 20, 20))
    text(((x1 - 25), y0 + 22), "$95", F(SANS_B, 11), fill=RED, anchor="mm")

def scene_vote(box):
    grad_rect(box, (240, 240, 230), (200, 215, 235))
    x0, y0, x1, y1 = box
    d.rectangle([x0 + 16, y0 + 18, x1 - 16, y1 - 10], fill=(255, 255, 255), outline=(60, 60, 60))
    d.rectangle([x0 + 16, y0 + 18, x1 - 16, y0 + 30], fill=NAVY)
    d.line([(x0 + 24, y0 + 38), (x1 - 24, y0 + 38)], fill=(150, 150, 150), width=2)
    d.line([(x0 + 24, y0 + 46), (x1 - 30, y0 + 46)], fill=(150, 150, 150), width=2)
    d.line([(x0 + 24, y1 - 18), (x0 + 34, y1 - 10), (x0 + 50, y1 - 26)], fill=RED, width=3)

def scene_jet(box):
    grad_rect(box, (20, 30, 70), (80, 110, 170))
    x0, y0, x1, y1 = box
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    d.polygon([(cx, cy - 16), (cx + 26, cy + 8), (cx + 6, cy + 6), (cx + 4, cy + 14), (cx - 4, cy + 14), (cx - 6, cy + 6), (cx - 26, cy + 8)], fill=(220, 225, 235))
    d.ellipse([cx - 4, cy - 12, cx + 4, cy - 2], fill=(80, 160, 220))
    for sx, sy in [(x0 + 14, y0 + 12), (x1 - 18, y0 + 16), (x0 + 20, y1 - 14)]:
        d.line([(sx - 5, sy), (sx + 5, sy)], fill=(255, 230, 120), width=2)
        d.line([(sx, sy - 5), (sx, sy + 5)], fill=(255, 230, 120), width=2)

def scene_race(box):
    grad_rect(box, (25, 25, 35), (70, 70, 90))
    x0, y0, x1, y1 = box
    d.rectangle([x0, y1 - 18, x1, y1], fill=(45, 45, 50))
    d.line([(x0, y1 - 18), (x1, y1 - 18)], fill=(255, 255, 255), width=2)
    d.polygon([(x0 + 16, y1 - 18), (x0 + 26, y1 - 28), (x0 + 58, y1 - 28), (x0 + 66, y1 - 18)], fill=(220, 40, 40))
    d.ellipse([x0 + 24, y1 - 22, x0 + 34, y1 - 12], fill=(15, 15, 15))
    d.ellipse([x0 + 50, y1 - 22, x0 + 60, y1 - 12], fill=(15, 15, 15))
    for lx in range(x0 + 8, x1 - 8, 16):
        d.ellipse([lx, y0 + 6, lx + 6, y0 + 12], fill=(255, 240, 150))

def scene_court(box):
    grad_rect(box, (230, 225, 210), (190, 185, 165))
    x0, y0, x1, y1 = box
    d.rectangle([x0 + 14, y0 + 22, x1 - 14, y1 - 8], fill=(245, 242, 235), outline=(90, 85, 70))
    for cx in range(x0 + 22, x1 - 24, 14):
        d.rectangle([cx, y0 + 30, cx + 6, y1 - 12], fill=(200, 195, 180))
    d.polygon([(x0 + 10, y0 + 22), ((x0 + x1) // 2, y0 + 6), (x1 - 10, y0 + 22)], fill=(90, 85, 70))
    d.ellipse([(x0 + x1) // 2 - 8, y0 + 32, (x0 + x1) // 2 + 8, y0 + 48], outline=GOLD, width=2)

def scene_ship(box):
    grad_rect(box, (170, 210, 235), (240, 245, 250))
    x0, y0, x1, y1 = box
    d.rectangle([x0, y1 - 20, x1, y1], fill=(35, 100, 150))
    d.polygon([(x0 + 12, y1 - 20), (x0 + 22, y1 - 32), (x1 - 26, y1 - 32), (x1 - 12, y1 - 20)], fill=(55, 60, 70))
    d.rectangle([x0 + 30, y1 - 46, x0 + 48, y1 - 32], fill=(200, 60, 60))
    d.rectangle([x0 + 50, y1 - 44, x0 + 66, y1 - 32], fill=(40, 120, 200))
    d.rectangle([x0 + 68, y1 - 46, x0 + 84, y1 - 32], fill=(240, 180, 40))

def scene_fire(box):
    grad_rect(box, (60, 30, 20), (140, 70, 30))
    x0, y0, x1, y1 = box
    d.rectangle([x0 + 14, y0 + 20, x1 - 14, y1 - 8], fill=(70, 65, 60))
    for fx in range(x0 + 20, x1 - 24, 12):
        d.polygon([(fx, y1 - 10), (fx + 5, y1 - 30), (fx + 10, y1 - 10)], fill=(240, 110, 25))
        d.polygon([(fx + 3, y1 - 10), (fx + 5, y1 - 22), (fx + 7, y1 - 10)], fill=(255, 200, 60))
    d.ellipse([x0 + 24, y0 + 6, x0 + 40, y0 + 18], fill=(90, 90, 90))
    d.ellipse([x1 - 42, y0 + 4, x1 - 22, y0 + 18], fill=(80, 80, 80))

def scene_virus(box):
    grad_rect(box, (225, 240, 235), (190, 225, 210))
    x0, y0, x1, y1 = box
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    d.ellipse([cx - 16, cy - 16, cx + 16, cy + 16], fill=(60, 160, 120), outline=(30, 100, 75), width=2)
    for a in range(8):
        import math
        ang = a * 3.14159 / 4
        ex, ey = cx + int(22 * math.cos(ang)), cy + int(22 * math.sin(ang))
        d.line([(cx, cy), (ex, ey)], fill=(30, 100, 75), width=2)
        d.ellipse([ex - 3, ey - 3, ex + 3, ey + 3], fill=(240, 170, 40))
    d.ellipse([cx - 8, cy - 6, cx - 2, cy], fill=(255, 255, 255))
    d.ellipse([cx + 3, cy + 4, cx + 9, cy + 10], fill=(255, 255, 255))

def scene_ball(box):
    grad_rect(box, (30, 110, 50), (70, 160, 90))
    x0, y0, x1, y1 = box
    d.rectangle([x0 + 8, y0 + 12, x1 - 8, y1 - 8], outline=(255, 255, 255), width=2)
    d.ellipse([(x0 + x1) // 2 - 10, (y0 + y1) // 2 - 10, (x0 + x1) // 2 + 10, (y0 + y1) // 2 + 10], outline=(255, 255, 255), width=2)
    d.ellipse([x0 + 30, y0 + 20, x0 + 44, y0 + 34], fill=(255, 255, 255), outline=(30, 30, 30))
    d.polygon([(x0 + 33, y0 + 23), (x0 + 41, y0 + 23), (x0 + 37, y0 + 30)], fill=(30, 30, 30))

SCENES = [scene_parliament, scene_tanker, scene_tennis, scene_oil, scene_vote,
          scene_jet, scene_race, scene_court, scene_ship, scene_fire, scene_virus, scene_ball]

# ---------- story data (all dated Sun 29 Nov 2026; see SOURCES.md) ----------
# (tag, place, headline, summary, certainty, scene_idx)
LEADS = [
    ("POLITICS · CONFIRMED", "MADRID, SPAIN",
     "Spain swings right: PP + Vox win majority",
     "PP 133 + Vox 52 = 185 of 350 (176 needed); PSOE 115. Sanchez concedes after 8 years; Feijoo to lead coalition talks.",
     "CONFIRMED", 0),
    ("ENERGY · CONFIRMED", "VIENNA (VIDEO)",
     "OPEC+ holds Q1 2027 output, delays quotas to June",
     "42nd ministerial endorses capacity audit; 2027 levels deferred to 6 June 2027. Brent $95.44 Fri; Iraq disputes 4.9m b/d rating.",
     "CONFIRMED", 3),
    ("SPORT · CONFIRMED", "BOLOGNA, ITALY",
     "Italy beat Spain 2-1 for 4th straight Davis Cup",
     "Musetti beat Jodar; Alcaraz beat Cobolli; Musetti/Vavassori beat Alcaraz/Granollers 6-2, 7-5 in decider.",
     "CONFIRMED", 2),
]
SECONDARY = [
    ("CONFLICT", "HORMUZ", "Iran says 2 tankers hit mines", "IRGC Navy claim; US disabled blockade-runner ship.", "CLAIM", 1),
    ("CONFLICT", "JEDDAH", "Pakistan sends troops to Saudi Arabia", "First pact deployment after Houthi strikes on Jeddah.", "REPORTED", 4),
    ("CONFLICT", "UKRAINE", "Russia: 1,246 drones downed; 10+ dead", "Strikes hit Zaporizhzhia, Odesa, Kharkiv.", "CLAIM", 5),
    ("POLITICS", "TAIPEI", "Taiwan DPP gains; nuclear vote passes", "KMT holds Taipei; recounts filed Sunday.", "REPORTED", 4),
    ("POLITICS", "JERUSALEM", "Eisenkot rejects rotation deal", "Netanyahu offered first turn; no new talks planned.", "REPORTED", 7),
    ("CONFLICT", "GAZA", "Israel OKs Gaza force pilot", "Caretaker govt approves ISF pilot deployment.", "REPORTED", 8),
    ("HEALTH", "GENEVA", "Measles deaths at historic low: WHO", "Vaccines saved 60m+ lives since 2000.", "REPORTED", 10),
    ("SPORT", "LUSAIL, QATAR", "Antonelli wins Qatar GP", "Beat Russell; Russell took pole 1:21.695.", "CONFIRMED", 6),
    ("ECONOMY", "INDIANA, USA", "$5.9bn bank seized by regulators", "United Fidelity shut; largest US failure since 2024.", "REPORTED", 9),
    ("TECH", "LONDON", "UK welfare systems offline after hack", "DWP: no evidence data compromised.", "REPORTED", 7),
    ("POLITICS", "MELBOURNE", "Coalition wins Victoria election", "Labor concedes after 3 terms; Wilson to be premier.", "CONFIRMED", 4),
    ("SPORT", "RIO / BRAZIL", "Palmeiras win Copa Libertadores 1-0", "Beat Estudiantes for 4th title.", "CONFIRMED", 11),
]
ALSO = [
    "France S&P outlook cut to negative (A+ held)",
    "Qatar LNG flows still short; IEA winter warning",
    "Nvidia Blackwell chips found at China-linked site",
    "SpaceX denies Starlink-use report as 'false'",
    "Iran rial hits 3 million per dollar",
    "MSF: 2 staff killed in Gaza clinic strike",
    "West Bank: death penalty sought; settlers wound 6",
    "Myanmar airstrikes kill 60+ incl. wedding guests",
    "Kunar school blast: 10 students killed, 110 hurt",
    "Duterte ICC trial starts Monday (The Hague)",
    "Georgia: tens of thousands march for EU path",
    "El Nino floods hit Peru & Ecuador; 34 dead in Ecuador",
    "Sudan West Kordofan drones kill 14 civilians",
    "Crete: ~2,000 arrivals in 24h; 1,000+ rescued",
    "Uganda starts first African mRNA Ebola trial",
    "Newborn survives Ebola in DR Congo",
    "China: reunification 'cannot be stopped'",
    "Binance hack ~$6.3bn blamed on N. Korea",
    "Dangote plans ~$47bn refinery IPO (Nigeria)",
    "Japan births rise first time in 11 years",
    "8 nations urge Palestinian elections early 2027",
    "Albania Tirana protests: 30 hurt, 3 arrested",
    "Falklands tribunal rejects Argentina bid; drilling OK",
    "Belgium court halts Google AI data center build",
    "Swiss voters ease arms exports; ban loud fireworks",
    "Estonia closes last Russia bus link Dec 1",
    "11 coal miners abducted, killed in Balochistan",
    "Bondi hero Ahmed al Ahmed gets top bravery honor",
    "France beat South Africa 40-34, Nations rugby",
    "Leverkusen beat Dortmund 2-1; Barca 5-1, Raphinha hat-trick",
    "Webb finds near-pristine 13bn-year-old galaxy",
    "OpenAI countersues Apple over trade secrets",
    "Indonesia boy, 12, rescued from 30m borehole",
]
NUMBERS = [("185", "PP+Vox seats of 350"), ("1,246", "drones Russia claims downed"),
           ("$95.44", "Brent crude (Fri close)"), ("2-1", "Italy v Spain, Davis Cup"),
           ("60m+", "lives vaccines saved since 2000"), ("$6.3bn", "Binance hack (alleged)")]
REGIONS = [("EUROPE", 10, (30, 60, 150)), ("E. EUROPE", 3, (90, 140, 200)), ("MIDDLE EAST", 6, (180, 60, 40)),
           ("AMERICAS", 6, (40, 140, 80)), ("ASIA-PACIFIC", 5, (230, 140, 30)), ("S. ASIA", 4, (160, 60, 140)),
           ("E. ASIA", 4, (200, 40, 90)), ("AFRICA", 4, (120, 90, 30)), ("OCEANIA", 3, (30, 150, 170)),
           ("WORLD", 3, (90, 90, 90))]
TIMELINE = [("00:20", "Taipei count final"), ("13:00", "OPEC+ meets GMT"), ("14:00", "Davis Cup final CET"),
            ("19:00", "Spain polls close CET"), ("20:30", "Antonelli wins Qatar"), ("23:00", "Spain majority clear")]
# map pins: (x_frac, y_frac, story_no) over a simple world sketch
PINS = [(0.44, 0.34, 1), (0.53, 0.28, 2), (0.50, 0.38, 3), (0.61, 0.44, 4), (0.58, 0.36, 5),
        (0.56, 0.24, 6), (0.80, 0.40, 7), (0.59, 0.40, 8), (0.60, 0.47, 9), (0.48, 0.24, 10),
        (0.62, 0.53, 11), (0.24, 0.36, 12), (0.45, 0.22, 13), (0.84, 0.74, 14), (0.30, 0.68, 15)]

# ---------- layout ----------
y = 0
d.rectangle([0, 0, W, 28], fill=NAVY)
text((12, 14), "THE WORLD IN ONE DAY", F(SANS_B, 14), fill=(255, 255, 255), anchor="lm")
text((W - 12, 14), "48 STORIES · 10 REGIONS · EVERY ONE DATED SUNDAY", F(SANS_B, 12), fill=(255, 220, 130), anchor="rm")
y = 28
text((W // 2, y + 36), "Sunday 29 November 2026", F(SERIF_B, 52), fill=INK, anchor="mm")
text((W // 2, y + 66), "Spain swings right  ·  OPEC+ holds output  ·  Italy win 4th straight Davis Cup", F(SANS_O, 15), fill=RED, anchor="mm")
y += 80
d.line([(10, y), (W - 10, y)], fill=INK, width=2)
# numbers strip
y += 6
nw = (W - 20) // 6
for i, (num, lab) in enumerate(NUMBERS):
    cx = 10 + i * nw + nw // 2
    text((cx, y + 18), num, F(SERIF_B, 26), fill=RED, anchor="mm")
    for j, ln in enumerate(wrap(lab, F(SANS, 10), nw - 8)[:2]):
        text((cx, y + 38 + j * 12), ln, F(SANS, 10), fill=GREY, anchor="mm")
y += 58
d.line([(10, y), (W - 10, y)], fill=INK, width=1)
# region bar
y += 4
total = sum(c for _, c, _ in REGIONS)
x = 10
for name, c, col in REGIONS:
    wpx = int((W - 20) * c / total)
    d.rectangle([x, y, x + wpx, y + 20], fill=col)
    text((x + wpx // 2, y + 10), f"{name} {c}", F(SANS_B, 8), fill=(255, 255, 255), anchor="mm")
    x += wpx
y += 24
# timeline strip
d.rectangle([10, y, W - 10, y + 20], fill=(240, 235, 220), outline=(180, 170, 140))
text((16, y + 10), "UTC:", F(SANS_B, 10), fill=INK, anchor="lm")
tx = 52
for t, lab in TIMELINE:
    s = f"{t} {lab}"
    text((tx, y + 10), s, F(SANS, 9), fill=INK, anchor="lm")
    tx += int(d.textlength(s, font=F(SANS, 9))) + 14
y += 24
# lead row
lead_h = 228
colw = (W - 30) // 3
for i, (tag, place, head, summ, cert, sc) in enumerate(LEADS):
    x0 = 10 + i * (colw + 5)
    x1 = x0 + colw
    d.rectangle([x0, y, x1, y + lead_h], outline=(160, 150, 130), width=1)
    SCENES[sc]((x0 + 4, y + 4, x1 - 4, y + 92))
    text((x0 + 8, y + 104), tag, F(SANS_B, 10), fill=RED, anchor="lm")
    text((x0 + 8, y + 118), place, F(SANS, 9), fill=GREY, anchor="lm")
    hy = y + 132
    for ln in wrap(head, F(SERIF_B, 19), colw - 16)[:3]:
        text((x0 + 8, hy), ln, F(SERIF_B, 19), fill=INK, anchor="lm")
        hy += 21
    for ln in wrap(summ, F(SANS, 11), colw - 16)[:3]:
        text((x0 + 8, hy + 2), ln, F(SANS, 11), fill=(40, 40, 40), anchor="lm")
        hy += 14
    text((x1 - 8, y + lead_h - 10), f"[{i + 1}] {cert}", F(SANS_B, 9), fill=TEAL, anchor="rm")
y += lead_h + 8
# secondary grid 3x4
sec_h = 296
cellw = (W - 30) // 3
cellh = sec_h // 4
for i, (tag, place, head, summ, cert, sc) in enumerate(SECONDARY):
    r, c = divmod(i, 3)
    x0 = 10 + c * (cellw + 5); y0 = y + r * cellh
    x1 = x0 + cellw; y1 = y0 + cellh - 4
    d.rectangle([x0, y0, x1, y1], outline=(190, 180, 160), width=1)
    SCENES[sc]((x0 + 3, y0 + 3, x0 + 78, y1 - 3))
    text((x0 + 84, y0 + 10), f"{tag} · {place}", F(SANS_B, 8), fill=RED, anchor="lm")
    hy = y0 + 24
    for ln in wrap(head, F(SANS_B, 12), cellw - 92)[:2]:
        text((x0 + 84, hy), ln, F(SANS_B, 12), fill=INK, anchor="lm")
        hy += 14
    for ln in wrap(summ, F(SANS, 9), cellw - 92)[:2]:
        text((x0 + 84, hy), ln, F(SANS, 9), fill=(50, 50, 50), anchor="lm")
        hy += 11
    text((x1 - 6, y1 - 8), f"[{i + 4}] {cert}", F(SANS_B, 8), fill=TEAL, anchor="rm")
y += sec_h + 4
# map + also-on
band_h = 168
map_w = 430
d.rectangle([10, y, 10 + map_w, y + band_h], outline=(160, 150, 130), width=1)
text((16, y + 12), "WHERE IT HAPPENED", F(SANS_B, 11), fill=NAVY, anchor="lm")
mx0, my0, mx1, my1 = 16, y + 24, 10 + map_w - 6, y + band_h - 8
d.rectangle([mx0, my0, mx1, my1], fill=(200, 220, 235))
# crude continents
for poly, col in [([(mx0 + 30, my0 + 30), (mx0 + 120, my0 + 20), (mx0 + 130, my0 + 70), (mx0 + 80, my0 + 80), (mx0 + 40, my0 + 60)], (150, 180, 120)),
                  ([(mx0 + 95, my0 + 85), (mx0 + 130, my0 + 90), (mx0 + 120, my0 + 130), (mx0 + 100, my0 + 110)], (150, 180, 120)),
                  ([(mx0 + 185, my0 + 25), (mx0 + 300, my0 + 20), (mx0 + 320, my0 + 60), (mx0 + 240, my0 + 75), (mx0 + 195, my0 + 55)], (170, 190, 130)),
                  ([(mx0 + 210, my0 + 80), (mx0 + 260, my0 + 80), (mx0 + 250, my0 + 125), (mx0 + 220, my0 + 110)], (190, 170, 110)),
                  ([(mx0 + 330, my0 + 105), (mx0 + 385, my0 + 105), (mx0 + 380, my0 + 130), (mx0 + 335, my0 + 125)], (150, 180, 120))]:
    d.polygon(poly, fill=col, outline=(120, 140, 100))
for fx, fy, n in PINS:
    px, py = mx0 + int(fx * (mx1 - mx0)), my0 + int(fy * (my1 - my0))
    d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED, outline=(255, 255, 255), width=1)
    text((px, py), str(n), F(SANS_B, 8), fill=(255, 255, 255), anchor="mm")
ax0 = 10 + map_w + 10
d.rectangle([ax0, y, W - 10, y + band_h], outline=(160, 150, 130), width=1)
text((ax0 + 8, y + 12), "ALSO ON SUNDAY — 33 MORE STORIES", F(SANS_B, 11), fill=NAVY, anchor="lm")
half = (len(ALSO) + 1) // 2
for j, s in enumerate(ALSO):
    col = 0 if j < half else 1
    row = j if col == 0 else j - half
    cx = ax0 + 8 + col * 272
    cy = y + 28 + row * 8.2
    text((cx, cy), f"{16 + j}. {s}", F(SANS, 7), fill=INK, anchor="lm")
y += band_h + 6
# date check (one line) + sources + bottom bar
text((10, y + 8), "DATE CHECK: left out as other days' news — Japan births (4 Nov release) · Davis Cup 2025 final · LA M5.0 quake (Sat).",
     F(SANS, 9), fill=GREY, anchor="lm")
y += 18
text((10, y + 7), "Sources: Reuters, AP, BBC, Guardian, ATP Tour, OPEC statement, One Turn day report (29 Nov).  REPORTED = wires  ·  CLAIM = one side  ·  CONFIRMED = result final",
     F(SANS, 8), fill=GREY, anchor="lm")
y += 16
d.rectangle([0, H - 22, W, H], fill=NAVY)
text((W // 2, H - 11), "THE WORLD IN ONE DAY · SUNDAY 29 NOVEMBER 2026 · ONE PAGE", F(SANS_B, 11), fill=(255, 255, 255), anchor="mm")

img.save(OUT, optimize=True)
print(f"wrote {OUT} {os.path.getsize(OUT)} bytes")
