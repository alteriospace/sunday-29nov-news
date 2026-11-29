#!/usr/bin/env python3
"""Builds design/page.html (1024x1024) for the 29 November 2026 news image, then renders entry.png with headless Chrome.

All stories live in the data below; scenes are hand-drawn inline SVG. Run: python3 design/build.py
"""
import html
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

DATE = "Sunday 29 November 2026"

# status tags: TODAY (scheduled/under way that day), OFFICIAL (authority/count), CONFIRMED (several outlets),
# REPORTED (one outlet/witnesses), CLAIM (one side's word, unverified)
TAG_COL = {"TODAY": "#1d4f91", "OFFICIAL": "#1f7a4a", "CONFIRMED": "#1f7a4a", "REPORTED": "#a86a00", "CLAIM": "#b3261e", "RESULT": "#1f7a4a"}

# ---------------------------------------------------------------- drawn scenes (viewBox 0 0 300 110)
SCENES = {
"spain": """
<rect width="300" height="110" fill="#f4e2b8"/>
<rect x="0" y="86" width="300" height="24" fill="#d9c08d"/>
<g transform="translate(26,22)"><rect x="0" y="0" width="64" height="16" fill="#aa151b"/><rect x="0" y="16" width="64" height="16" fill="#f1bf00"/><rect x="0" y="32" width="64" height="16" fill="#aa151b"/><rect x="-3" y="-4" width="3" height="70" fill="#5b4a33"/></g>
<g transform="translate(118,30)"><polygon points="0,18 60,0 120,18" fill="#3a3f4b"/><rect x="6" y="18" width="108" height="6" fill="#4b5263"/>
<g fill="#ecebe6"><rect x="12" y="26" width="9" height="30"/><rect x="30" y="26" width="9" height="30"/><rect x="48" y="26" width="9" height="30"/><rect x="66" y="26" width="9" height="30"/><rect x="84" y="26" width="9" height="30"/><rect x="102" y="26" width="9" height="30"/></g><rect x="2" y="56" width="116" height="6" fill="#4b5263"/></g>
<g transform="translate(250,38)"><rect x="-22" y="14" width="44" height="34" rx="3" fill="#1d4f91"/><rect x="-14" y="12" width="28" height="4" fill="#0e2a52"/><rect x="-10" y="-10" width="20" height="26" fill="#fff" stroke="#333" stroke-width="1.2"/><path d="M-6 2 l4 5 l8 -10" stroke="#1f7a4a" stroke-width="3" fill="none"/></g>
<rect x="100" y="9" width="100" height="18" rx="3" fill="#aa151b"/><text x="150" y="22" font-size="11" font-weight="800" fill="#fff" text-anchor="middle" font-family="Arial">176 OF 350 SEATS</text>
""",
"hormuz": """
<rect width="300" height="110" fill="#cfe0ec"/>
<path d="M0 40 Q40 30 80 44 L80 0 L0 0Z" fill="#c2ab84"/><path d="M220 0 L300 0 L300 36 Q260 46 220 30Z" fill="#c2ab84"/>
<rect x="0" y="56" width="300" height="54" fill="#2f6f9a"/>
<path d="M0 64 q15 -5 30 0 t30 0 t30 0 t30 0 t30 0 t30 0 t30 0 t30 0 t30 0 t30 0" stroke="#7fb3d5" stroke-width="2" fill="none"/>
<g transform="translate(60,34)"><polygon points="0,22 150,22 140,36 8,36" fill="#2b2b2b"/><rect x="10" y="14" width="118" height="8" fill="#8b1e1e"/><rect x="112" y="0" width="22" height="14" fill="#e8e8e8"/><rect x="118" y="-8" width="5" height="8" fill="#444"/></g>
<g transform="translate(96,30)"><path d="M0 8 L8 -14 L14 4 L24 -20 L28 2 L40 -10 L36 10Z" fill="#f08a24"/><path d="M8 8 L14 -4 L18 6 L26 -8 L28 8Z" fill="#ffd23f"/></g>
<g fill="#6b6b6b" opacity=".75"><circle cx="110" cy="10" r="9"/><circle cx="124" cy="6" r="7"/><circle cx="98" cy="4" r="6"/></g>
<g transform="translate(225,86)"><circle r="8" fill="#222"/><g stroke="#222" stroke-width="2"><line x1="0" y1="-12" x2="0" y2="12"/><line x1="-12" y1="0" x2="12" y2="0"/><line x1="-9" y1="-9" x2="9" y2="9"/><line x1="-9" y1="9" x2="9" y2="-9"/></g></g>
<text x="247" y="90" font-size="10" font-weight="800" fill="#fff" font-family="Arial">MINE</text>
""",
"taiwan": """
<rect width="300" height="110" fill="#dfeaf3"/>
<g fill="#9fb3c6"><rect x="0" y="54" width="40" height="56"/><rect x="44" y="40" width="30" height="70"/><rect x="230" y="46" width="34" height="64"/><rect x="268" y="60" width="32" height="50"/></g>
<g transform="translate(82,8)" fill="#5c7186"><rect x="14" y="88" width="30" height="14"/><rect x="16" y="74" width="26" height="14"/><rect x="18" y="60" width="22" height="14"/><rect x="20" y="46" width="18" height="14"/><rect x="22" y="32" width="14" height="14"/><rect x="24" y="18" width="10" height="14"/><rect x="28" y="0" width="2" height="18"/></g>
<g transform="translate(140,14)"><rect width="150" height="80" rx="6" fill="#fff" stroke="#c9d3dc"/>
<rect x="10" y="12" width="88" height="20" rx="3" fill="#1b3f8b"/><text x="16" y="27" font-size="13" font-weight="800" fill="#fff" font-family="Arial">KMT</text><text x="138" y="28" font-size="18" font-weight="900" fill="#1b3f8b" text-anchor="end" font-family="Arial">11</text>
<rect x="10" y="38" width="80" height="20" rx="3" fill="#1b9e4b"/><text x="16" y="53" font-size="13" font-weight="800" fill="#fff" font-family="Arial">DPP</text><text x="138" y="54" font-size="18" font-weight="900" fill="#1b9e4b" text-anchor="end" font-family="Arial">10</text>
<text x="10" y="74" font-size="10" fill="#555" font-family="Arial">IND 1 · DPP from 5 to 10</text></g>
""",
"victoria": """
<rect width="300" height="110" fill="#e6eef7"/>
<rect y="84" width="300" height="26" fill="#b9c9a6"/>
<g transform="translate(20,26)"><rect width="96" height="58" fill="#e9dcc2"/><polygon points="-6,0 48,-20 102,0" fill="#c8b48e"/><g fill="#fff"><rect x="10" y="10" width="8" height="40"/><rect x="28" y="10" width="8" height="40"/><rect x="46" y="10" width="8" height="40"/><rect x="64" y="10" width="8" height="40"/><rect x="82" y="10" width="8" height="40"/></g></g>
<g transform="translate(140,18)"><rect width="148" height="22" rx="3" fill="#1c4e9c"/><text x="8" y="16" font-size="12" font-weight="800" fill="#fff" font-family="Arial">COALITION</text><text x="140" y="16" font-size="12" font-weight="900" fill="#fff" text-anchor="end" font-family="Arial">WINS</text>
<rect y="28" width="40" height="22" rx="3" fill="#d0312d"/><text x="46" y="44" font-size="12" font-weight="800" fill="#d0312d" font-family="Arial">LABOR</text>
<text y="70" font-size="11" fill="#333" font-family="Arial">12 years of Labor rule end</text></g>
""",
"israel": """
<rect width="300" height="110" fill="#f2ead8"/>
<rect x="40" y="62" width="220" height="12" rx="2" fill="#7a5a3a"/><rect x="56" y="74" width="8" height="30" fill="#5d432a"/><rect x="236" y="74" width="8" height="30" fill="#5d432a"/>
<g transform="translate(92,26)"><circle r="14" fill="#c99a78"/><rect x="-18" y="14" width="36" height="24" rx="8" fill="#2b3a55"/></g>
<g transform="translate(208,26)"><circle r="14" fill="#d9ab86"/><rect x="-18" y="14" width="36" height="24" rx="8" fill="#3b4a35"/></g>
<path d="M120 18 Q150 -2 180 18" stroke="#1d4f91" stroke-width="3" fill="none" marker-end="url(#ah)"/>
<path d="M180 30 Q150 50 120 30" stroke="#a86a00" stroke-width="3" fill="none"/>
<rect x="114" y="66" width="72" height="16" rx="2" fill="#fff"/><text x="150" y="78" font-size="9.5" font-weight="800" text-anchor="middle" fill="#333" font-family="Arial">ROTATION?</text>
""",
"ukraine": """
<rect width="300" height="110" fill="#1d2440"/>
<g fill="#ffd94a" opacity=".9"><circle cx="30" cy="16" r="1.5"/><circle cx="90" cy="10" r="1.5"/><circle cx="160" cy="18" r="1.5"/><circle cx="260" cy="12" r="1.5"/></g>
<g fill="#0c1022"><rect x="0" y="66" width="34" height="44"/><rect x="38" y="52" width="28" height="58"/><rect x="70" y="72" width="40" height="38"/><rect x="190" y="58" width="30" height="52"/><rect x="224" y="70" width="40" height="40"/><rect x="268" y="50" width="32" height="60"/></g>
<g fill="#ffcf5a"><rect x="44" y="60" width="4" height="4"/><rect x="54" y="72" width="4" height="4"/><rect x="198" y="66" width="4" height="4"/><rect x="276" y="62" width="4" height="4"/></g>
<g transform="translate(124,40)"><polygon points="0,0 26,8 0,16 6,8" fill="#b7bcc8"/></g><g transform="translate(170,24)"><polygon points="0,0 22,7 0,14 5,7" fill="#b7bcc8"/></g>
<g transform="translate(150,76)"><path d="M0 0 L8 -24 L14 -6 L24 -30 L28 -4 L40 -18 L36 6Z" fill="#f05a28"/></g>
<rect x="184" y="22" width="110" height="18" rx="3" fill="#ffd500"/><text x="239" y="35" font-size="11" font-weight="900" fill="#0057b7" text-anchor="middle" font-family="Arial">141 OF 162 DOWN</text>
""",
"myanmar": """
<rect width="300" height="110" fill="#efe1c6"/>
<rect y="84" width="300" height="26" fill="#a98b5c"/>
<g transform="translate(40,40)"><polygon points="0,20 50,0 100,20" fill="#b8402d"/><rect x="8" y="20" width="84" height="26" fill="#e9d5a8"/><rect x="40" y="28" width="16" height="18" fill="#6b4a2b"/></g>
<g fill="#d9a441"><path d="M150 52 l10 -20 l10 20z"/><path d="M178 52 l10 -26 l10 26z"/></g>
<g transform="translate(232,28)"><path d="M0 10 L10 -10 L16 6 L28 -16 L30 8 L42 -6 L36 18Z" fill="#f08a24"/></g>
<g transform="translate(200,10)"><polygon points="0,6 40,0 46,6 40,12" fill="#4a4a4a"/><rect x="14" y="-2" width="4" height="16" fill="#4a4a4a"/></g>
<rect x="44" y="22" width="96" height="18" rx="3" fill="#b3261e"/><text x="92" y="35" font-size="11" font-weight="900" fill="#fff" text-anchor="middle" font-family="Arial">30+ KILLED</text>
""",
"saudi": """
<rect width="300" height="110" fill="#26365c"/>
<g fill="#16213a"><rect x="0" y="70" width="300" height="40"/><rect x="40" y="40" width="16" height="70"/><polygon points="44,40 48,14 52,40" /><rect x="120" y="54" width="30" height="56"/><rect x="200" y="46" width="22" height="64"/><rect x="250" y="60" width="36" height="50"/></g>
<path d="M20 30 Q120 0 190 32" stroke="#f3b04b" stroke-width="2.5" fill="none" stroke-dasharray="5 4"/>
<path d="M290 92 Q240 50 196 34" stroke="#8fd3ff" stroke-width="2.5" fill="none"/>
<g transform="translate(193,33)"><circle r="12" fill="#ffd23f"/><circle r="6" fill="#fff"/></g>
<rect x="8" y="72" width="112" height="16" rx="3" fill="#1f7a4a"/><text x="64" y="84" font-size="10.5" font-weight="900" fill="#fff" text-anchor="middle" font-family="Arial">INTERCEPTED</text>
""",
"davis": """
<rect width="300" height="110" fill="#2d6a46"/>
<rect x="20" y="16" width="260" height="84" fill="#3c8a5a" stroke="#fff" stroke-width="2"/>
<line x1="150" y1="16" x2="150" y2="100" stroke="#fff" stroke-width="2"/><line x1="20" y1="58" x2="280" y2="58" stroke="#fff" stroke-width="1"/>
<g transform="translate(70,40)"><rect width="44" height="14" fill="#009246"/><rect y="14" width="44" height="0"/></g>
<g transform="translate(52,34)"><rect width="16" height="24" fill="#009246"/><rect x="16" width="16" height="24" fill="#fff"/><rect x="32" width="16" height="24" fill="#ce2b37"/></g>
<g transform="translate(200,34)"><rect width="48" height="8" fill="#aa151b"/><rect y="8" width="48" height="8" fill="#f1bf00"/><rect y="16" width="48" height="8" fill="#aa151b"/></g>
<text x="150" y="86" font-size="13" font-weight="900" fill="#fff" text-anchor="middle" font-family="Arial">ITA  v  ESP</text>
<g transform="translate(150,30)"><path d="M-10 -10 h20 v8 a10 10 0 0 1 -20 0z" fill="#e3b341"/><rect x="-3" y="6" width="6" height="8" fill="#e3b341"/><rect x="-8" y="14" width="16" height="4" fill="#e3b341"/></g>
<circle cx="250" cy="80" r="6" fill="#d7f34a"/>
""",
"swiss": """
<rect width="300" height="110" fill="#dfe9f2"/>
<path d="M0 80 L50 30 L80 56 L120 14 L170 70 L210 36 L260 76 L300 44 L300 110 L0 110Z" fill="#9db3c5"/>
<path d="M110 24 L120 14 L130 26 Z M200 44 L210 36 L218 46Z" fill="#fff"/>
<g transform="translate(24,14)"><rect width="40" height="40" fill="#d52b1e"/><rect x="16" y="7" width="8" height="26" fill="#fff"/><rect x="7" y="16" width="26" height="8" fill="#fff"/></g>
<g transform="translate(150,40)" font-family="Arial" font-weight="900" font-size="11"><rect x="-70" y="0" width="64" height="20" rx="3" fill="#fff" stroke="#333"/><text x="-38" y="14" text-anchor="middle" fill="#222">PENSION</text>
<rect x="2" y="0" width="64" height="20" rx="3" fill="#fff" stroke="#333"/><text x="34" y="14" text-anchor="middle" fill="#222">ARMS</text>
<rect x="-70" y="24" width="64" height="20" rx="3" fill="#fff" stroke="#333"/><text x="-38" y="38" text-anchor="middle" fill="#222">TAX</text>
<rect x="2" y="24" width="64" height="20" rx="3" fill="#fff" stroke="#333"/><text x="34" y="38" text-anchor="middle" fill="#222">FIREWORKS</text></g>
""",
"usa": """
<rect width="300" height="110" fill="#5d6b7d"/>
<g fill="#3c4655"><ellipse cx="80" cy="22" rx="60" ry="18"/><ellipse cx="190" cy="18" rx="70" ry="20"/></g>
<path d="M150 30 l-12 22 h10 l-8 20 l20 -28 h-10 l8 -14z" fill="#ffd23f"/>
<g stroke="#9fc3e6" stroke-width="2"><line x1="40" y1="44" x2="34" y2="58"/><line x1="70" y1="46" x2="64" y2="60"/><line x1="220" y1="42" x2="214" y2="56"/><line x1="250" y1="44" x2="244" y2="58"/></g>
<rect y="86" width="300" height="24" fill="#2f3640"/>
<g transform="translate(36,66) rotate(-10)"><path d="M0 8 L60 4 L70 0 L74 4 L66 10 L60 12 L0 12Z" fill="#e9edf2"/><path d="M26 8 L40 -8 L46 -8 L38 9Z" fill="#c9d1db"/></g>
<rect x="178" y="70" width="116" height="18" rx="3" fill="#1d4f91"/><text x="236" y="83" font-size="11" font-weight="900" fill="#fff" text-anchor="middle" font-family="Arial">3M+ FLYERS</text>
""",
}

HEROES = [
    dict(n=1, scene="spain", place="MADRID · SNAP ELECTION", tag="TODAY",
         head="Spain votes in a snap poll that could end Sánchez's rule",
         body="38.7m are eligible to fill 350 seats; 176 make a majority. Final polls: PP ~31–32%, PSOE ~29–31%, Vox ~17–19%. Polls close 20:00; first results 22:30.",
         src="Interior Ministry · Reuters"),
    dict(n=2, scene="hormuz", place="STRAIT OF HORMUZ · IRAN WAR", tag="CLAIM",
         head="Iran says tanker hit a mine and caught fire off Hormuz",
         body="Its army says 3 tankers entered a closed zone with trackers off; one struck a mine, two turned back. Ship unnamed. Iran also says a US drone hit a fishing boat off Sirik.",
         src="Iranian army · AP · Al Jazeera"),
    dict(n=3, scene="taiwan", place="TAIPEI · LOCAL ELECTIONS", tag="CONFIRMED",
         head="Count ends: KMT keeps Taipei, DPP doubles its map",
         body="KMT 11 councils, DPP 10, one independent. Chiang Wan-an holds Taipei; the DPP flips Taichung and 5 others. Saturday's vote, counted into Sunday; CEC to certify.",
         src="CEC · Focus Taiwan"),
]

CARDS = [
    dict(n=4, scene="victoria", place="MELBOURNE · VICTORIA", tag="CONFIRMED",
         head="Jess Wilson, 36, starts work as premier",
         body="Coalition landslide ends 12 years of Labor; Greens may become opposition.", src="ABC · AAP"),
    dict(n=5, scene="israel", place="HERZLIYA · ISRAEL", tag="REPORTED",
         head="Netanyahu meets Eisenkot over rotation",
         body="He offered Eisenkot the first turn as PM; rivals call it a stall. Deadline 6 Dec.", src="CNN · AFP"),
    dict(n=6, scene="ukraine", place="KYIV · WAR", tag="OFFICIAL",
         head="162 Russian drones overnight; 7 dead in Nizhyn",
         body="Ukraine downs 141; Russia says it hit 1,246 Ukrainian drones.", src="Ukraine Air Force · AP"),
    dict(n=7, scene="myanmar", place="MOE BYE · MYANMAR", tag="REPORTED",
         head="Air strikes on wedding, market kill 30+",
         body="About 21 died at a wedding of displaced people, 5 of them children.", src="AFP · Al Jazeera"),
    dict(n=8, scene="saudi", place="RIYADH · YEMEN WAR", tag="OFFICIAL",
         head="Saudis shoot down Houthi missiles",
         body="Coalition says missiles aimed at Riyadh and the east were destroyed; Houthis claim the airport.", src="Saudi coalition · Arab News"),
    dict(n=9, scene="davis", place="BOLOGNA · TENNIS", tag="TODAY",
         head="Davis Cup final: Italy v Spain",
         body="Rematch of 2025 final at 15:00 CET; Alcaraz leads Spain, Sinner out injured.", src="ITF · Davis Cup"),
    dict(n=10, scene="swiss", place="BERN · REFERENDUMS", tag="TODAY",
         head="Swiss vote on four questions",
         body="VAT for 13th pension, couples' tax, arms exports and a fireworks ban.", src="Swiss govt · Al Jazeera"),
    dict(n=11, scene="usa", place="UNITED STATES · TRAVEL", tag="OFFICIAL",
         head="Busiest flying day meets a new storm",
         body="TSA expects 3m+ screened; storms hit the Ohio Valley and Southeast.", src="TSA · AccuWeather"),
]

ALSO = [
    ("Lusail", "Russell starts Qatar GP from pole; Antonelli 2nd, Norris 3rd", "F1"),
    ("Kamchatka", "M6.7 quake at 01:15 local, 188 km deep; no tsunami", "USGS"),
    ("Sirik, Iran", "Army says US drone hit fishing boat; 2 rescued, 1 missing", "IRNA"),
    ("Moscow", "Russia says 123 drones downed on approach to the capital", "Mayor"),
    ("Rostov", "Ukrainian drones set Novoshakhtinsk refinery ablaze", "Reuters"),
    ("Bila Tserkva", "Three hurt, one killed in Kyiv in overnight strikes", "Officials"),
    ("Hormuz", "Iran navy: strait stays shut until its demands are met", "IRNA"),
    ("Jerusalem", "Eisenkot bloc holds 48 seats, 13 short of a majority", "Knesset"),
    ("Mrauk-U", "Market in Rakhine hit in same wave of junta strikes", "Witnesses"),
    ("Jizan", "Houthis claim refinery, gas plant, radars as targets", "Houthi media"),
    ("Taichung", "DPP ends 8 years of KMT rule in Taiwan's 2nd city", "Focus Taiwan"),
    ("Hsinchu City", "Independent backed by KMT and TPP takes the seat", "CEC"),
    ("Melbourne", "Ex-premier Carroll lost his own seat of Niddrie", "ABC"),
    ("Madrid", "Pollsters expect turnout up on the 2023 election", "Mapa Electoral"),
    ("Bologna", "Italy lead Spain 8–6 in Davis Cup meetings since 1932", "ITF"),
    ("Bern", "Polls close at noon; tallies by canton through the day", "Swiss govt"),
    ("Washington", "TSA record to beat: 3,134,613 on 30 Nov 2025", "TSA"),
    ("Lagos", "Senator Adebule buried at Ikoyi as campaigns pause", "Vanguard"),
    ("Plateau, Nigeria", "Death toll from village attack rises to 22", "Local media"),
    ("Manila", "Coast Guard accuses China of illegal survey in its EEZ", "PCG"),
    ("New Delhi", "Opposition vows to fight delimitation bill due Monday", "Congress"),
]

NUMBERS = [
    ("38.7M", "Spaniards eligible to vote"),
    ("11 · 10", "KMT v DPP councils, Taiwan"),
    ("141/162", "Russian drones downed"),
    ("30+", "killed in Myanmar air strikes"),
    ("3M+", "US air travellers expected"),
    ("4", "Swiss questions on the ballot"),
]

REGIONS = [("EUROPE", 10, "#1d4f91"), ("MIDDLE EAST", 8, "#a86a00"), ("ASIA", 8, "#b3261e"), ("OCEANIA", 2, "#2f7f86"),
           ("AMERICAS", 2, "#5a3f8c"), ("AFRICA", 2, "#3e7a2a")]

TIMELINE = [("00:14", "Taiwan count ends (Taipei)"), ("09:00", "Spain polls open"), ("12:00", "Swiss polls close"),
            ("15:00", "Davis Cup final"), ("20:00", "Spain polls close"), ("22:30", "first Spanish results")]

# pins on the map (lon, lat, number)
PINS = [(-3.7, 40.4, 1), (56.3, 26.6, 2), (121.5, 25.0, 3), (145.0, -37.8, 4), (34.8, 32.2, 5), (30.5, 50.4, 6),
        (94.0, 20.0, 7), (46.7, 24.7, 8), (11.3, 44.5, 9), (7.4, 46.9, 10), (-84.0, 37.0, 11)]

DATECHECK = ("Left out as older news: Kuwait drone kills 2 Italians (Thu 26), Kordofan displacement (Fri 27), MSF clinic strike in Gaza (Sat 28). "
             "Taiwan and Victoria voted Sat 28: their final count and new premier are Sunday's. Kamchatka: 01:15 Sun local. "
             "Iranian, Houthi and Russian figures are their own claims.")


def esc(s):
    return html.escape(s, quote=True)


def tag(t):
    return f'<span class="tag" style="background:{TAG_COL[t]}">{t}</span>'


def scene(key, h):
    return f'<svg class="scene" viewBox="0 0 300 110" preserveAspectRatio="xMidYMid slice" style="height:{h}px">{SCENES[key]}</svg>'


def map_svg():
    # equirectangular: x = (lon+180)/360*W, y = (90-lat)/180*H, cropped to lat 70..-50
    W, H = 300, 150
    def xy(lon, lat):
        return (lon + 180) / 360 * W, (70 - lat) / 120 * H
    # coarse continents as polygons (lon,lat)
    conts = [
        [(-168, 66), (-140, 70), (-95, 70), (-60, 58), (-52, 47), (-80, 25), (-97, 18), (-85, 10), (-78, 8), (-105, 22), (-118, 32), (-125, 48), (-150, 60)],
        [(-80, 10), (-60, 10), (-35, -6), (-40, -22), (-58, -38), (-68, -52), (-75, -40), (-72, -18), (-81, -4)],
        [(-10, 36), (-9, 43), (0, 50), (10, 55), (28, 70), (60, 70), (100, 72), (140, 70), (170, 66), (160, 58), (135, 40), (122, 30), (108, 20), (100, 8), (80, 8), (72, 20), (58, 24), (48, 30), (35, 36), (26, 40), (12, 44), (0, 38)],
        [(-17, 15), (-10, 35), (10, 37), (32, 31), (43, 12), (51, 11), (40, -15), (33, -26), (20, -35), (12, -18), (8, 4), (-8, 5)],
        [(114, -22), (122, -18), (136, -12), (146, -18), (153, -28), (146, -39), (135, -34), (116, -34)],
    ]
    out = [f'<svg viewBox="0 0 {W} {H}" class="map">', f'<rect width="{W}" height="{H}" fill="#d8e6ef"/>']
    for c in conts:
        pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in (xy(lo, la) for lo, la in c))
        out.append(f'<polygon points="{pts}" fill="#efe6d2" stroke="#c9b991" stroke-width=".6"/>')
    for lon, lat, n in PINS:
        x, y = xy(lon, lat)
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6.2" fill="#b3261e" stroke="#fff" stroke-width="1"/>'
                   f'<text x="{x:.1f}" y="{y+3:.1f}" font-size="7.5" font-weight="800" fill="#fff" text-anchor="middle" font-family="Arial">{n}</text>')
    out.append("</svg>")
    return "".join(out)


def build():
    hero_html = "".join(f'''
<div class="hero"><div class="num">{s["n"]}</div>{scene(s["scene"], 100)}
<div class="txt"><div class="place">{esc(s["place"])} {tag(s["tag"])}</div>
<div class="h1">{esc(s["head"])}</div><div class="body">{esc(s["body"])}</div><div class="src">{esc(s["src"])}</div></div></div>''' for s in HEROES)
    card_html = "".join(f'''
<div class="card"><div class="num sm">{s["n"]}</div>{scene(s["scene"], 58)}
<div class="txt"><div class="place">{esc(s["place"])} {tag(s["tag"])}</div>
<div class="h2">{esc(s["head"])}</div><div class="body sm">{esc(s["body"])}</div><div class="src">{esc(s["src"])}</div></div></div>''' for s in CARDS)
    nums = "".join(f'<div class="n"><b>{esc(a)}</b><span>{esc(b)}</span></div>' for a, b in NUMBERS)
    regions = "".join(f'<span class="chip" style="background:{c}">{r} {k}</span>' for r, k, c in REGIONS)
    tl = "".join(f'<span><b>{t}</b> {esc(x)}</span>' for t, x in TIMELINE)
    also = "".join(f'<li><b>{i}</b> <i>{esc(p)}</i> — {esc(t)} <em>({esc(s)})</em></li>' for i, (p, t, s) in enumerate(ALSO, start=12))
    total = len(HEROES) + len(CARDS) + len(ALSO)
    page = f'''<!doctype html><html><head><meta charset="utf-8"><style>
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:1024px;height:1024px;overflow:hidden}}
body{{background:#f7f2e7;color:#1a1a1a;font-family:"Helvetica Neue",Arial,sans-serif;padding:10px 12px}}
.top{{display:flex;justify-content:space-between;font-size:10.5px;font-weight:800;letter-spacing:.12em;color:#1a1a1a;border-bottom:2px solid #1a1a1a;padding-bottom:3px}}
.top .r{{color:#555}}
.mast{{display:flex;align-items:flex-end;justify-content:space-between;margin-top:2px}}
h1{{font-family:Georgia,"Times New Roman",serif;font-size:58px;line-height:1;letter-spacing:-.5px;font-weight:700}}
.deck{{font-family:Georgia,serif;font-size:14.5px;color:#9c1c14;margin-top:3px;font-style:italic}}
.chips{{display:flex;gap:4px;margin:5px 0 4px;flex-wrap:nowrap}}
.chip{{color:#fff;font-size:10px;font-weight:800;letter-spacing:.06em;padding:2px 7px;border-radius:2px}}
.tl{{background:#1a2233;color:#e9eef5;font-size:10.5px;padding:3px 8px;display:flex;gap:14px;white-space:nowrap}}
.tl b{{color:#ffd23f}} .tl .lab{{color:#ffd23f;font-weight:800;letter-spacing:.08em}}
.heroes{{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:6px}}
.hero,.card{{position:relative;background:#fff;border:1px solid #cdbf9f;overflow:hidden}}
.scene{{display:block;width:100%}}
.num{{position:absolute;left:6px;top:6px;width:24px;height:24px;border-radius:50%;background:#9c1c14;color:#fff;font-weight:900;font-size:13px;display:flex;align-items:center;justify-content:center;border:2px solid #fff;z-index:2}}
.num.sm{{width:19px;height:19px;font-size:10.5px;left:4px;top:4px}}
.txt{{padding:5px 8px 5px}}
.place{{font-size:9.5px;font-weight:800;letter-spacing:.08em;color:#9c1c14;display:flex;justify-content:space-between;align-items:center}}
.tag{{color:#fff;font-size:8.5px;padding:1px 5px;border-radius:2px;letter-spacing:.06em}}
.h1{{font-family:Georgia,serif;font-weight:700;font-size:18.5px;line-height:1.08;margin:3px 0 3px}}
.h2{{font-family:Georgia,serif;font-weight:700;font-size:14.5px;line-height:1.1;margin:2px 0 2px}}
.body{{font-size:11px;line-height:1.27;color:#262626}}
.body.sm{{font-size:10.4px;line-height:1.26}}
.src{{font-size:8.5px;color:#777;letter-spacing:.06em;text-transform:uppercase;margin-top:2px}}
.nums{{display:grid;grid-template-columns:repeat(6,1fr);background:#9c1c14;color:#fff;margin-top:6px}}
.nums .n{{padding:4px 6px;border-right:1px solid rgba(255,255,255,.3);text-align:center}}
.nums b{{display:block;font-family:Georgia,serif;font-size:21px;line-height:1.05}}
.nums span{{font-size:9.3px;opacity:.95}}
.cards{{display:grid;grid-template-columns:repeat(4,1fr);gap:7px;margin-top:6px}}
.bottom{{display:grid;grid-template-columns:minmax(0,1fr) 252px;gap:8px;margin-top:6px}}
.also h3,.side h3{{font-size:10.5px;font-weight:900;letter-spacing:.1em;border-bottom:2px solid #1a1a1a;margin-bottom:2px;padding-bottom:1px}}
.also ul{{list-style:none;columns:2;column-gap:12px;font-size:9.9px;line-height:1.52}}
.also li{{break-inside:avoid;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.also li b{{color:#9c1c14}} .also li i{{font-style:normal;font-weight:700}} .also li em{{color:#777;font-style:normal}}
.map{{display:block;width:100%;border:1px solid #cdbf9f}}
.check{{margin-top:5px;border:2px solid #9c1c14;padding:3px 6px;font-size:8.9px;line-height:1.28;color:#333}}
.check b{{color:#9c1c14}}
.foot{{font-size:8.6px;color:#666;margin-top:3px;letter-spacing:.02em}}
</style></head><body>
<div class="top"><span>THE WORLD IN ONE DAY · DAILY EDITION</span><span class="r">{total} DATED STORIES · 6 REGIONS · ALL TIME ZONES</span></div>
<div class="mast"><div><h1>{DATE}</h1>
<div class="deck">Spain votes · Iran claims a tanker mined off Hormuz · Taiwan's count ends · Victoria's new premier · Davis Cup final</div></div></div>
<div class="chips">{regions}</div>
<div class="tl"><span class="lab">SUNDAY HOUR BY HOUR (CET)</span>{tl}</div>
<div class="heroes">{hero_html}</div>
<div class="nums">{nums}</div>
<div class="cards">{card_html}</div>
<div class="bottom"><div class="also"><h3>ALSO ON SUNDAY 29 NOVEMBER — {len(ALSO)} MORE</h3><ul>{also}</ul></div>
<div class="side"><h3>WHERE IT HAPPENED · PINS 1–11</h3>{map_svg()}
<div class="check"><b>DATE CHECK.</b> {esc(DATECHECK)}</div></div></div>
<div class="foot">Drawn scenes, not photographs. Sources named on each story. TODAY = scheduled or under way on 29 Nov · OFFICIAL = an authority's figure · CLAIM = one side's word.</div>
</body></html>'''
    with open(os.path.join(HERE, "page.html"), "w", encoding="utf-8") as f:
        f.write(page)


def render():
    out = os.path.join(HERE, "render.png")
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                    "--window-size=1024,1024", f"--screenshot={out}", "file://" + os.path.join(HERE, "page.html")],
                   check=True, capture_output=True)
    return out


if __name__ == "__main__":
    build()
    p = render()
    print(p, os.path.getsize(p))
