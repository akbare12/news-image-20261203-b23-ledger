#!/usr/bin/env python3
"""Render the 3 December 2026 world-news ledger (1024x1024 PNG)."""
from PIL import Image, ImageDraw, ImageFont
import textwrap

W = H = 1024
INK = (24, 32, 26)
GREEN = (13, 42, 26)
GREEN2 = (20, 64, 38)
PAPER = (247, 241, 222)
GOLD = (201, 154, 62)
RED = (176, 48, 42)
CREAM = (250, 246, 230)
GREY = (92, 96, 88)

FD = "/usr/share/fonts/truetype/dejavu/"
def font(name, size):
    return ImageFont.truetype(FD + name, size)
SERIF = "DejaVuSerif-Bold.ttf"
BOLD = "DejaVuSans-Bold.ttf"
SANS = "DejaVuSans.ttf"

REGION = {
    "EUROPE": (38, 84, 150), "MIDEAST": (176, 48, 42),
    "AFRICA": (196, 116, 28), "ASIA": (24, 128, 110),
    "AMERICAS": (104, 62, 150), "OCEANIA": (20, 140, 160),
}
REGION_BRIGHT = {
    "EUROPE": (110, 170, 240), "MIDEAST": (240, 110, 95),
    "AFRICA": (245, 170, 80), "ASIA": (80, 210, 185),
    "AMERICAS": (190, 150, 245), "OCEANIA": (90, 210, 235),
}

# (region, tag, headline, deck, source) -- leads first, in posting order
LEADS = [
    ("MIDEAST", "HORMUZ · SHIPPING", "Tanker hits a sea mine in the Strait of Hormuz",
     "Iran's IRGC says a tanker exploded leaving by the southern route under US air cover.", "Reuters", "MINE"),
    ("ASIA", "NEPAL · DISASTER", "Nepal declares 3,915 flood-missing dead; toll 5,366",
     "Families of August's glacial-flood victims can now get death certificates; 70,000+ remain displaced.", "BBC", "5,366"),
    ("EUROPE", "KYIV · WAR", "Missile hits Kyiv shopping centre, killing four",
     "Obolon roof strike, day three of daytime attacks; 33 civilians killed in three days.", "BBC", "4 DEAD"),
]

ENTRIES = [
    ("EUROPE", "BLACK SEA · WAR", "Russia says it struck 2 cargo vessels off Odesa",
     "Moscow claims the ships carried weapons for Ukraine, southwest of Odesa overnight.", "Reuters"),
    ("EUROPE", "GERMANY · DIPLOMACY", "Berlin summons Russia's ambassador over Kyiv",
     "Foreign office acts after embassy damage; Pistorius warns of escalation potential.", "DW"),
    ("EUROPE", "KHARKIV · WAR", "Russian strike injures nine in Kharkiv",
     "Mayor Terehov confirms the casualties as strikes hit cities across Ukraine.", "Al Jazeera"),
    ("EUROPE", "NATO · BRUSSELS", "Rubio warns Ukraine war could spread wider",
     "Poland urges missile shootdowns; Kremlin threatens retaliation if allies act.", "BBC"),
    ("EUROPE", "DENMARK · DEFENCE", "Denmark signs nuclear pact with France",
     "Copenhagen deepens deterrence cooperation as Europe rethinks its security.", "Reuters"),
    ("EUROPE", "NORWAY · NOBEL", "Labour drops Nobel Peace Prize committee chair",
     "Frydnes not renominated a week before the ceremony; no reason given.", "BBC"),
    ("EUROPE", "EU · VISAS", "EU agrees tougher visa checks for Russians",
     "Ministers strengthen restrictions and security screening for Schengen entry.", "AP"),
    ("EUROPE", "EU · ENERGY", "European gas falls 4.5% as LNG flows rise",
     "EU moves to scrap storage mandate; bought 44% of Russia's LNG this year.", "OilPrice"),
    ("EUROPE", "FRANCE · NUCLEAR", "Macron to announce eight new EPR reactors",
     "Paris says nuclear power is an edge in the AI race and long-term supply.", "RFI"),
    ("EUROPE", "SPAIN · POLITICS", "PP and Vox open talks to form a government",
     "Feijoo meets Abascal; unclear whether Vox will join the cabinet.", "La Nacion"),
    ("EUROPE", "FRANCE · JUSTICE", "Syrian ex-general extradited to France",
     "Bassam al-Hassan, wanted over the 2013 Ghouta chemical attacks, now in custody.", "RFI"),
    ("MIDEAST", "WEST BANK · CHURCHES", "Pope condemns settler attacks on churches",
     "Leo calls the graffiti attacks racist and anti-Christian; a rabbi calls them a prank.", "CBC"),
    ("MIDEAST", "LEBANON · UN", "UN: Israel likely committed war crimes in Lebanon",
     "Report finds reasonable grounds; US State Department calls it biased.", "Le Monde"),
    ("MIDEAST", "ISRAEL · COALITION", "Eisenkot back on track as Bennett allies defect",
     "Six lawmakers break away; government promised before 6 Dec deadline.", "BBC"),
    ("MIDEAST", "GAZA · FLOODS", "Floods swamp 20,000+ Gaza tents; two children drown",
     "A five-year-old and a six-year-old reportedly die; hospitals also flooded.", "Al Jazeera"),
    ("MIDEAST", "GAZA · FORCE", "Up to 500 troops to deploy in Gaza within 60 days",
     "US commander of the international force gives first concrete timeline.", "Straits Times"),
    ("MIDEAST", "RIYADH · ATTACK", "Houthi debris injures four people in Riyadh",
     "Group says it targeted airport and military sites; 4 Syrian officers died at a base.", "Al Jazeera"),
    ("MIDEAST", "SYRIA · US AID", "Trump clears Syria for US military assistance",
     "Damascus ruled eligible for defence equipment in a marked policy shift.", "Middle East Eye"),
]

ENTRIES += [
    ("AFRICA", "SUDAN · DIPLOMACY", "UAE withdraws from Sudan peace Quad",
     "Exit from US-led group adds doubt; UN reports drone hit on Nyala aid guesthouse.", "Reuters"),
    ("AFRICA", "MAURITANIA · MIGRANTS", "100+ feared dead on boat off Mauritania",
     "395 left Senegal, 171 survived; 15,754 Canaries arrivals in November.", "BBC"),
    ("AFRICA", "GAMBIA · ELECTION", "Gambia prepares to vote with marbles Saturday",
     "Barrow seeks a third term against five rivals at 1,773 polling stations.", "Wisdom"),
    ("AFRICA", "CONGO · EBOLA", "Congo starts human trial of Ebola vaccine",
     "New vaccine reaches testing during an ongoing outbreak; efficacy still unknown.", "Al Jazeera"),
    ("AFRICA", "KENYA · OIL", "Kenya begins commercial oil production in Turkana",
     "Ruto launches Gulf Energy project targeting 20,000 barrels a day at first.", "AFP"),
    ("AFRICA", "ETHIOPIA · POLITICS", "Ethiopia approves shift to presidential system",
     "Parliament backs amendments; Abiy plans to become president in Apr 2027.", "Reuters"),
    ("AFRICA", "CAF AWARDS · SPORT", "Hakimi and Chawinga named Africa's best players",
     "Morocco's Hakimi keeps his title; Malawi's Chawinga wins the women's award.", "RFI"),
    ("AFRICA", "UGANDA · MUSIC", "Singer Jose Chameleone dies at 47",
     "Chronic pancreatitis given as cause; Museveni orders a state funeral Tuesday.", "Africanews"),
    ("AMERICAS", "NVIDIA · SENATE", "Huang admits some Nvidia chips smuggled to China",
     "Senate Banking hearing presses CEO on export controls and spy-link claims.", "Guardian"),
    ("AMERICAS", "BITCOIN · SECURITY", "Bitcoin falls 8% as tech firms urge encryption",
     "OpenAI, Anthropic and Microsoft warn change cannot wait after NSA warning.", "CNBC"),
    ("ASIA", "CHINA · DIPLOMACY", "Kim Jong Un ends first state visit to China",
     "Tianjin port tour closes trip; Xi and Kim agree to deepen cooperation.", "Euronews"),
    ("ASIA", "INDIA · PARLIAMENT", "India upper house backs expanding parliament",
     "Seats rise 550 to 850, districts redrawn; state legislatures decide next.", "BBC"),
    ("ASIA", "PAPUA · UNREST", "At least 17 killed in Indonesia's Papua unrest",
     "Six children and a police officer among dead; Wamena hospital counted 36.", "Guardian"),
    ("OCEANIA", "PNG · BOUGAINVILLE", "PNG rejects Bougainville independence vote",
     "Parliament refuses 2019 referendum; Marape offers 15 years' self-rule.", "ABC"),
    ("ASIA", "BANGLADESH · POLITICS", "Hasina says she will return later this month",
     "Not on 16 Dec, she says; an aide to PM Tarique Rahman says she will be arrested.", "Hindu"),
    ("AMERICAS", "EPSTEIN FILES · US", "Congress sends Epstein files bill to Trump",
     "Senate passes Act II unanimously after House 419-4; signing still unclear.", "Euronews"),
    ("AMERICAS", "SUPREME COURT · GUNS", "Court weighs bans on AR-15-style rifles",
     "Conservative majority appears inclined to bar state bans; ruling expected later.", "BBC"),
    ("AMERICAS", "FORT HOOD · JUSTICE", "Fort Hood shooter's execution set for Saturday",
     "Nidal Hasan, who killed 13 in 2009, files last-minute Supreme Court appeal.", "Sky News"),
    ("AMERICAS", "TIJUANA · STORM", "Record storm floods Tijuana and Southern California",
     "One man presumed dead in California; hundreds evacuated in Tijuana.", "BBC"),
    ("AMERICAS", "EL SALVADOR · TRIAL", "Mass trial of 500+ Barrio 18 suspects begins",
     "Single trial covers nearly 15,000 alleged crimes; critics question fairness.", "Fox News"),
    ("AMERICAS", "HAITI · SECURITY", "Haitian and Salvadoran troops retake facilities",
     "2,500 Salvadoran troops back forces regaining power plant and Coast Guard HQ.", "UPI"),
    ("AMERICAS", "ARGENTINA · POVERTY", "Argentina poverty rose to 43.4% in third quarter",
     "UCA observatory reports rise as peso falls and central bank intervenes.", "BA Times"),
    ("AMERICAS", "BAD BUNNY · MUSIC", "Bad Bunny tops Spotify Wrapped a record fifth time",
     "Puerto Rican star again the platform's most-streamed artist worldwide.", "Spotify"),
]
assert len(LEADS) + len(ENTRIES) == 44, len(LEADS) + len(ENTRIES)

def wrap(draw, text, fnt, width):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width or not cur:
            cur = trial
        else:
            lines.append(cur); cur = word
    if cur:
        lines.append(cur)
    return lines

def scene(d, kind, x, y, w, h):
    sky = {"MINE": (214, 226, 232), "5,366": (220, 232, 224), "4 DEAD": (232, 220, 200)}[kind]
    d.rectangle([x, y, x + w, y + h], fill=sky)
    if kind == "MINE":
        d.polygon([(x+18, y+h-6), (x+52, y+h-14), (x+196, y+h-14), (x+228, y+h-6)], fill=(38, 52, 66))
        d.rectangle([x+150, y+h-22, x+182, y+h-14], fill=(176, 48, 42))
        d.rectangle([x+66, y+h-19, x+146, y+h-14], fill=(92, 96, 88))
        for i in range(7):
            wx = x + 8 + i * 38
            d.arc([wx, y+h-13, wx+30, y+h-2], 180, 360, fill=(38, 84, 150), width=3)
        mx, my = x + w - 34, y + h - 18
        for a in range(0, 360, 45):
            import math
            d.line([mx, my, mx + 13*math.cos(math.radians(a)), my + 13*math.sin(math.radians(a))], fill=(24, 32, 26), width=3)
        d.ellipse([mx-8, my-8, mx+8, my+8], fill=(24, 32, 26))
    elif kind == "5,366":
        d.polygon([(x, y+h), (x+70, y+4), (x+140, y+h)], fill=(70, 110, 88))
        d.polygon([(x+96, y+h), (x+176, y+10), (x+w, y+h)], fill=(52, 92, 72))
        d.polygon([(x+58, y+16), (x+70, y+4), (x+84, y+16), (x+70, y+22)], fill=CREAM)
        for i in range(3):
            wy = y + h - 12 + i * 5
            d.line([x+6, wy, x+w-6, wy-4], fill=(38, 120, 170), width=3)
    else:
        for i, bh in enumerate([14, 20, 16, 22, 12]):
            bx = x + 14 + i * 52
            d.rectangle([bx, y+h-bh, bx+40, y+h], fill=(120, 104, 84))
            for r in range(2):
                for c in range(3):
                    d.rectangle([bx+6+c*12, y+h-bh+4+r*8, bx+11+c*12, y+h-bh+8+r*8], fill=(250, 230, 170))
        d.polygon([(x+118, y+1), (x+140, y+12), (x+104, y+12)], fill=RED)
        d.ellipse([x+w-36, y+2, x+w-16, y+22], fill=(232, 160, 60))

def main():
    img = Image.new("RGB", (W, H), GREEN)
    d = ImageDraw.Draw(img)
    # ledger spine + paper sheet
    d.rectangle([0, 0, 46, H], fill=(8, 28, 17))
    for i in range(9):
        d.ellipse([16, 60 + i * 112, 30, 74 + i * 112], outline=GOLD, width=2)
    d.rectangle([46, 12, 1012, 1012], fill=PAPER)
    d.line([84, 12, 84, 1012], fill=(214, 140, 130), width=2)
    # masthead band
    d.rectangle([46, 12, 1012, 116], fill=GREEN2)
    d.text((100, 24), "THE DAY LEDGER", font=font(SERIF, 46), fill=CREAM)
    d.text((102, 80), "44 ENTRIES POSTED  ·  6 CONTINENTS  ·  BALANCED AT CLOSE OF DAY",
           font=font(BOLD, 13), fill=GOLD)
    d.text((1012-16, 26), "THURSDAY", font=font(BOLD, 20), fill=CREAM, anchor="ra")
    d.text((1012-16, 52), "3 DECEMBER 2026", font=font(BOLD, 20), fill=GOLD, anchor="ra")
    # DATE CHECK strip (two lines)
    d.rectangle([46, 116, 1012, 156], fill=(244, 224, 168))
    d.text((100, 121), "DATE CHECK — every entry below is dated Thu 3 Dec 2026 and posted today.",
           font=font(BOLD, 13), fill=INK)
    d.text((100, 139), "Not reposted from Wed 2 Dec: 25 killed across Ukraine that day; the embassy damage itself (Berlin's summons is entry 05).",
           font=font(SANS, 11), fill=(70, 60, 30))
    # lead entries 01-03
    lx, ly, lw, lh, gap = 66, 166, 302, 160, 11
    for i, (region, tag, head, deck, src, stat) in enumerate(LEADS):
        x = lx + i * (lw + gap)
        dark_card = i == 2
        col = REGION_BRIGHT[region] if dark_card else REGION[region]
        head_col = CREAM if dark_card else INK
        deck_col = (208, 218, 202) if dark_card else (58, 62, 56)
        d.rectangle([x, ly, x+lw, ly+lh], fill=(18, 52, 34) if dark_card else CREAM,
                    outline=(70, 120, 88) if dark_card else (190, 180, 150), width=1)
        d.rectangle([x, ly, x+lw, ly+7], fill=col)
        d.text((x+12, ly+13), f"{i+1:02d}", font=font(SERIF, 26), fill=col)
        d.text((x+58, ly+16), tag, font=font(BOLD, 11), fill=col)
        d.text((x+58, ly+31), src.upper(), font=font(SANS, 9), fill=GREY)
        d.text((x+lw-12, ly+13), stat, font=font(BOLD, 17), fill=(240, 110, 95) if dark_card else RED, anchor="ra")
        yy = ly + 50
        for line in wrap(d, head, font(BOLD, 16), lw-24)[:2]:
            d.text((x+12, yy), line, font=font(BOLD, 16), fill=head_col); yy += 20
        for line in wrap(d, deck, font(SANS, 11), lw-24)[:2]:
            d.text((x+12, yy), line, font=font(SANS, 11), fill=deck_col); yy += 14
        scene(d, stat, x+12, ly+lh-30, lw-24, 24)
    # ledger columns: entries 04-44 in four ruled columns
    top = 334
    d.rectangle([758, top-8, 1012, 958], fill=(18, 52, 34))
    d.text((66, top), "LEDGER ENTRIES 04–44", font=font(BOLD, 13), fill=GREEN2)
    d.text((994, top), "DEBIT: FACT  ·  CREDIT: SOURCE", font=font(BOLD, 11), fill=(216, 172, 84), anchor="ra")
    d.line([66, top+20, 994, top+20], fill=GOLD, width=2)
    cols, colw, cgap, rowh = 4, 226, 8, 53
    per = [11, 10, 10, 10]
    idx = 0
    for c in range(cols):
        x = 66 + c * (colw + cgap)
        for r in range(per[c]):
            region, tag, head, deck, src = ENTRIES[idx]
            n = idx + 4; idx += 1
            y = top + 26 + r * rowh
            dark_col = c == 3
            col = REGION_BRIGHT[region] if dark_col else REGION[region]
            head_col = CREAM if dark_col else INK
            deck_col = (192, 202, 186) if dark_col else (74, 78, 70)
            d.rectangle([x, y+2, x+24, y+20], fill=col)
            d.text((x+12, y+4), f"{n:02d}", font=font(BOLD, 10),
                   fill=(16, 32, 22) if dark_col else CREAM, anchor="ma")
            d.text((x+29, y+1), f"{tag} · {src.upper()}", font=font(BOLD, 8), fill=col)
            yy = y + 10
            for line in wrap(d, head, font(BOLD, 11.5), colw-29)[:2]:
                d.text((x+29, yy), line, font=font(BOLD, 11.5), fill=head_col); yy += 12
            for line in wrap(d, deck, font(SANS, 9), colw-29)[:2]:
                d.text((x+29, yy), line, font=font(SANS, 9), fill=deck_col); yy += 10
            d.line([x, y+rowh-3, x+colw, y+rowh-3],
                   fill=(52, 96, 68) if dark_col else (216, 206, 178), width=1)
    # balance footer
    fy = 958
    d.rectangle([46, fy, 1012, 1012], fill=GREEN2)
    d.text((100, fy+8), "BALANCE:  EUROPE 12  ·  AMERICAS 10  ·  MIDDLE EAST 8  ·  AFRICA 8  ·  ASIA 5  ·  OCEANIA 1  =  44",
           font=font(BOLD, 13), fill=CREAM)
    d.text((100, fy+30), "Ledger closed Thu 3 Dec 2026 · Sources named per entry: BBC, Reuters, AP, Al Jazeera, Guardian, CNBC and wires.",
           font=font(SANS, 11), fill=GOLD)
    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)

if __name__ == "__main__":
    main()
