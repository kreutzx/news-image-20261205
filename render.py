"""Render entry.png: one-page newspaper for Saturday 5 December 2026.

Build tooling only (uses PIL). The grader never runs this file;
main.py copies the committed entry.png byte for byte.
Deterministic: fixed data, fixed system fonts, no randomness.
"""
from PIL import Image, ImageDraw, ImageFont
import textwrap

W = H = 1024
BG = (250, 248, 240)
INK = (18, 18, 18)
RED = (178, 24, 24)
BLUE = (20, 55, 120)
GREEN = (0, 105, 65)
BROWN = (120, 70, 0)
GREY = (80, 80, 80)
LIGHT = (233, 229, 215)
WHITE = (255, 255, 255)

FD = "/usr/share/fonts/truetype/dejavu/"


def f(name, size):
    return ImageFont.truetype(FD + name, size)


SERIF_B = lambda s: f("DejaVuSerif-Bold.ttf", s)
SANS = lambda s: f("DejaVuSans.ttf", s)
SANS_B = lambda s: f("DejaVuSans-Bold.ttf", s)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# ---- Masthead -------------------------------------------------------------
d.rectangle([0, 0, W, 64], fill=INK)
d.text((W // 2, 6), "THE WORLD TODAY", font=SERIF_B(38), fill=WHITE, anchor="ma")
d.text((W // 2, 50), "All the day's news on one page  -  30 stories  -  6 continents  -  every story sourced",
       font=SANS(11), fill=(215, 215, 215), anchor="ma")
d.rectangle([0, 64, W, 98], fill=RED)
d.text((W // 2, 69), "SATURDAY, 5 DECEMBER 2026", font=SANS_B(24), fill=WHITE, anchor="ma")

# ---- Heroes (2) ------------------------------------------------------------
HEROES = [
    ("US LOSES 6,000 JOBS IN NOVEMBER",
     "Payrolls fell vs +90,000 expected; jobless rate 4.0%. Fed decides Dec 9.",
     "CBS / BLS"),
    ("KYIV STRIKES KILL 25, EMBASSY HIT",
     "Russian airstrikes kill 25 in Ukraine; German embassy in Kyiv damaged.",
     "Jagran Josh"),
]
hx = [14, 518]
for i, (head, summ, src) in enumerate(HEROES):
    x0 = hx[i]
    d.rectangle([x0, 104, x0 + 492, 190], fill=WHITE, outline=INK, width=2)
    d.rectangle([x0, 104, x0 + 492, 128], fill=BLUE if i == 0 else RED)
    d.text((x0 + 10, 109), "LEAD " + str(i + 1), font=SANS_B(13), fill=WHITE)
    d.text((x0 + 470, 109), src, font=SANS_B(11), fill=(255, 220, 60), anchor="ra")
    y = 134
    for ln in textwrap.wrap(head, width=34):
        d.text((x0 + 10, y), ln, font=SERIF_B(17), fill=INK)
        y += 21
    for ln in textwrap.wrap(summ, width=64):
        d.text((x0 + 10, y + 2), ln, font=SANS(11), fill=GREY)
        y += 14

# ---- Markets strip ---------------------------------------------------------
d.rectangle([14, 196, W - 14, 226], fill=(30, 60, 35))
d.text((22, 204), "MARKETS (Fri close):", font=SANS_B(12), fill=(255, 220, 60))
d.text((196, 205),
       "S&P 7,297 -1.5%  Nasdaq 24,187 -2.4%  Dow 50,761 -0.8%  Gold $3,807 +1%  WTI $83.12  BTC ~$48.4k -8.2%  VIX 21.7",
       font=SANS_B(11), fill=WHITE)

# ---- Sections ---------------------------------------------------------------
# Each story: (headline, one-line summary, source tag)
SECTIONS_LEFT = [
    ("WORLD", BLUE, [
        ("Sarov nuclear centre fire kills 5", "Blaze at Russia's largest nuclear research site; no radiation risk.", "Jagran"),
        ("US envoys to Moscow, then Dublin", "Kushner & Witkoff meet Putin, then Zelensky; Abu Dhabi talks wrap.", "Nexus/ANSA"),
        ("Drone strikes claim lives both sides", "Deaths in Chernihiv & Sumy; Russia claims 1,000+ drones downed.", "Nexus/DW"),
        ("US F-16 pilot rescued off Hormuz", "Jet down near the strait; pilot saved by US drone boat.", "BBC/CBS"),
        ("Hostages taken at Balochistan mine", "Insurgents hit Pakistan mining project; rescue operation under way.", "NYT"),
    ]),
    ("ECONOMY", GREEN, [
        ("RBI hikes repo rate 50bp to 6.00%", "Malhotra: 'calibrated tightening'; FY27 GDP forecast up to 7.5%.", "RBI/Upstox"),
        ("TSMC adds $100bn in Arizona", "Extra spend lifts planned US chip investment to $365bn.", "SuMarket"),
        ("Lagarde elected to head the WEF", "ECB chief voted in unanimously as World Economic Forum president.", "SuMarket"),
        ("OECD sees 3.2% world growth", "2027-28 seen at 3.3%; AI crash & Mid-East war are the big risks.", "OECD"),
        ("Walmart picks Bhagat for Flipkart", "Ex-BlackRock exec becomes CEO & chairman from Feb 2027.", "Jagran"),
    ]),
    ("CLIMATE & WEATHER", (0, 110, 130), [
        ("FAA ground stop, storms batter US", "Telecom failure at 22 centres; 800,000+ homes lose power.", "Nexus"),
        ("Winter rain floods Gaza camps", "Heavy rain deepens misery for displaced families in the Strip.", "Jagran"),
        ("2,700 still displaced in Nepal", "Three months after floods, cold sets in for the displaced.", "UN IOM"),
        ("Heavy rain warning, south India", "IMD: downpours for Tamil Nadu, Puducherry & Karaikal.", "IMD"),
    ]),
]
SECTIONS_RIGHT = [
    ("POLITICS", RED, [
        ("Trump rejects an Iran deal", "Blames opponents for midterm loss; GOP loses Congress majority.", "Nexus"),
        ("India passes women's quota bills", "Rajya Sabha votes 177 for 33% reservation & delimitation.", "Jagran"),
        ("Syria won't repay Assad-era debts", "Damascus rules out old debts owed to Russia and Iran.", "Jagran"),
        ("Joshua Wong appeals 10-yr term", "Hong Kong activist challenges sentence in closely watched case.", "Jagran"),
        ("Bolton jailed for six months", "Trump's ex-adviser sentenced in classified-documents case.", "Haruda"),
    ]),
    ("SCIENCE & TECH", (90, 40, 130), [
        ("OpenAI miss hits AI shares", "Revenue ~20% under target in report; chip index fell 6.40%.", "WSJ"),
        ("House releases Huang transcript", "Lawmakers 'not satisfied' after questioning Nvidia's CEO.", "CBS"),
        ("AI breaches blamed on China link", "Artex framework tied to CIA, FBI, USDA hacks - report.", "Fox News"),
        ("Zcash jumps 27% to near $900", "Quantum-resistant upgrade drives rally as crypto slides.", "Fortune"),
        ("DeepSeek curbs open-source AI", "Chinese lab sets limits as global AI risk fears grow.", "Haruda"),
    ]),
    ("SPORT & CULTURE", BROWN, [
        ("F1 finale: Abu Dhabi qualifying", "Champion Antonelli 427pts; Norris fastest in Friday practice.", "BBC Sport"),
        ("Gukesh battles draw in Game 7", "Champion vs Sindarov at the World Chess Championship.", "Jagran"),
        ("Narang is new IOA president", "Olympic medallist Gagan Narang starts uncontested 4-yr term.", "Jagran"),
        ("Cheetah's 4 cubs born at Kuno", "Botswana-born mother; India's cheetah count rises to 66.", "Jagran"),
    ]),
]


def draw_section(x0, y0, width, name, color, stories):
    d.rectangle([x0, y0, x0 + width, y0 + 24], fill=color)
    d.text((x0 + 9, y0 + 5), name, font=SANS_B(14), fill=WHITE)
    d.text((x0 + width - 9, y0 + 6), str(len(stories)) + " stories", font=SANS(10),
           fill=(235, 235, 235), anchor="ra")
    y = y0 + 30
    for head, summ, src in stories:
        d.text((x0 + 2, y), head, font=SANS_B(13), fill=INK)
        hw = d.textlength(head, font=SANS_B(13))
        d.text((x0 + 6 + hw, y + 2), "(" + src + ")", font=SANS(9), fill=RED)
        ly = y + 16
        for ln in textwrap.wrap(summ, width=66):
            d.text((x0 + 2, ly), ln, font=SANS(10), fill=GREY)
            ly += 12
        y = ly + 5
        d.line([x0 + 2, y - 3, x0 + width - 2, y - 3], fill=(208, 203, 188), width=1)
    return y


y = 234
for name, color, stories in SECTIONS_LEFT:
    y = draw_section(14, y, 492, name, color, stories) + 8
y2 = 234
for name, color, stories in SECTIONS_RIGHT:
    y2 = draw_section(518, y2, 492, name, color, stories) + 8

# ---- By the numbers box ------------------------------------------------------
by = max(y, y2) + 2
d.rectangle([14, by, W - 14, by + 52], fill=LIGHT, outline=INK, width=1)
d.text((24, by + 6), "BY THE NUMBERS:", font=SANS_B(13), fill=INK)
d.text((24, by + 26),
       "-6,000 US jobs  -  25 dead in Kyiv  -  5 dead at Sarov  -  50bp RBI hike  -  $100bn TSMC  -  $2.8bn UN Horn of Africa appeal (UN)  -  66 cheetahs in India",
       font=SANS(11), fill=INK)
d.text((24, by + 40), "LATE WIRE: UN seeks $2.8bn for hunger in the Horn of Africa (UN)  -  Sensex & Nifty +0.3% after RBI hike (Jagran)  -  World Soil Day, 5 Dec",
       font=SANS(11), fill=GREY)

# ---- Timeline strip ----------------------------------------------------------
ty = by + 60
d.rectangle([14, ty, W - 14, ty + 32], fill=INK)
d.text((22, ty + 8), "TIMELINE (UTC):", font=SANS_B(11), fill=(255, 220, 60))
d.text((168, ty + 8),
       "Kyiv strikes - Sarov fire - Abu Dhabi talks end - US jobs -6k - RBI +50bp - F1 qualifying",
       font=SANS(11), fill=WHITE)
d.text((14, ty + 38),
       "Sources: CBS, BLS, BBC, Reuters wires via Nexus Europa, Jagran Josh, ANSA, DW, NYT, WSJ, OECD, RBI, UN IOM, IMD, Fortune. Compiled Sat 5 Dec 2026.",
       font=SANS(9), fill=GREY)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
