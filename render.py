"""Render a deterministic one-page world-news graphic."""

from collections import Counter
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

WIDTH = HEIGHT = 1024
BACKGROUND = (16, 20, 24)
TEXT = (235, 239, 242)
MUTED = (158, 168, 178)
GRID = (38, 44, 52)
CHIP_BG = (42, 49, 58)
CHIP_TEXT = (205, 211, 217)
RED = (220, 70, 48)
AMBER = (181, 139, 75)
BLUEGRAY = (104, 126, 145)

STORIES = [
    {"date": "7 DEC", "region": "USA", "field": "SPORT", "headline": "NFL Monday night: Cowboys visit Seahawks at Lumen Field in Week 13 clash"},
    {"date": "7 DEC", "region": "EUROPE", "field": "SPORT", "headline": "Serie A Monday: Venezia host Sassuolo before Fiorentina face Cagliari to close round 14"},
    {"date": "7 DEC", "region": "LATAM", "field": "SPORT", "headline": "La Liga closes matchday 15 with Sevilla hosting Malaga in Monday night game"},
    {"date": "7 DEC", "region": "ASIA", "field": "SPORT", "headline": "AFC Champions League Elite matchday six: Al Hilal host Al Ain as Pakhtakor face Tractor"},
    {"date": "7 DEC", "region": "USA", "field": "SPORT", "headline": "NHL Monday: Avalanche visit Islanders to open a four-game league slate"},
    {"date": "7 DEC", "region": "SAUDI", "field": "SPORT", "headline": "Saudi Pro League matchweek 10 wraps with Abha against Al Kholood on Monday"},
    {"date": "7 DEC", "region": "USA", "field": "CULTURE", "headline": "Kennedy Center Honors salute Anka, Foster, Garcia, Mamet and Mandrell in Washington"},
    {"date": "7 DEC", "region": "USA", "field": "SPACE", "headline": "SpaceX Falcon 9 set to launch OneWeb 21 from Vandenberg at 15:50 UTC"},
    {"date": "7 DEC", "region": "AFRICA", "field": "POLITICS", "headline": "Gambia's count enters final stretch with Barrow leading third-term bid over Darboe"},
    {"date": "7 DEC", "region": "MEAST", "field": "ECONOMY", "headline": "Oil markets brace for Monday open after five tankers ablaze in Strait of Hormuz"},
    {"date": "7 DEC", "region": "JAPAN", "field": "ECONOMY", "headline": "BOJ plan to lift rate to 1.5% looms over Asian markets in week ahead"},
    {"date": "7 DEC", "region": "EUROPE", "field": "ECONOMY", "headline": "EU envoys face pressure to salvage 2028-2034 budget after Ukraine funding deadlock"},
    {"date": "7 DEC", "region": "MEAST", "field": "POLITICS", "headline": "Gulf states weigh Hormuz security response as Araghchi holds talks in Doha"},
    {"date": "7 DEC", "region": "USA", "field": "CULTURE", "headline": "Amy Grant, Michael W Smith and CeCe Winans bring Christmas show to T-Mobile Center"},
    {"date": "6 DEC", "region": "MEAST", "field": "CONFLICT", "headline": "Israeli military kills chief of Hamas' armed wing in Gaza City strike"},
    {"date": "6 DEC", "region": "MEAST", "field": "DISASTER", "headline": "IRGC says five oil tankers catch fire crossing Strait of Hormuz on unauthorised route"},
    {"date": "6 DEC", "region": "UKRAINE", "field": "CONFLICT", "headline": "Five killed and 40 injured in Russian strikes on southeastern Ukraine"},
    {"date": "6 DEC", "region": "UKRAINE", "field": "CONFLICT", "headline": "MI6 chief says over 600,000 Russian troops killed in Ukraine war"},
    {"date": "6 DEC", "region": "UKRAINE", "field": "POLITICS", "headline": "CIA chief says Putin unlikely to weigh Ukraine peace deal before winter ends"},
    {"date": "6 DEC", "region": "EUROPE", "field": "POLITICS", "headline": "Le Pen meets Meloni in Rome as she eyes new European alliances"},
    {"date": "6 DEC", "region": "ASIA", "field": "CONFLICT", "headline": "Australian among eight killed as militants storm Barrick's Reko Diq mine camp"},
    {"date": "6 DEC", "region": "JAPAN", "field": "ECONOMY", "headline": "BOJ tells government it plans to raise benchmark rate to 1.5% next week"},
    {"date": "6 DEC", "region": "JAPAN", "field": "DEFENCE", "headline": "Hegseth says United States expects Japan to spend more on defence"},
    {"date": "6 DEC", "region": "KOREA", "field": "POLITICS", "headline": "North Korea says China summit concludes most significant year in bilateral ties"},
    {"date": "6 DEC", "region": "CHINA", "field": "DEFENCE", "headline": "China coast guard expels Japanese fishing boat from disputed waters"},
    {"date": "6 DEC", "region": "LATAM", "field": "DISASTER", "headline": "Heavy rains trigger floods and landslides in Ecuador as El Nino intensifies"},
    {"date": "6 DEC", "region": "INDIA", "field": "POLITICS", "headline": "Modi showers petals on Deepathoon pillar during Madurai temple visit"},
    {"date": "6 DEC", "region": "USA", "field": "SPORT", "headline": "NFL Week 13 Sunday slate headlined by Lions-Falcons meeting in Atlanta"},
    {"date": "6 DEC", "region": "UK", "field": "SPORT", "headline": "Man United beat Coventry 3-1; City held 1-1 by Brentford in Premier League Sunday"},
    {"date": "6 DEC", "region": "SAUDI", "field": "SPORT", "headline": "Kopylov upsets Adesanya by decision at UFC Fight Night in Riyadh"},
    {"date": "6 DEC", "region": "OCEANIA", "field": "SPORT", "headline": "Niemann wins Australian Open playoff over Hisatsune as McIlroy fades"},
    {"date": "6 DEC", "region": "VATICAN", "field": "CULTURE", "headline": "Pope Leo condemns attacks on Ukrainian civilians, urges Gaza flood relief"},
    {"date": "6 DEC", "region": "AFRICA", "field": "HEALTH", "headline": "Two workers transporting Ebola supplies killed in Congo attack, WHO says"},
    {"date": "6 DEC", "region": "ASIA", "field": "DEFENCE", "headline": "Protesters rally in Hokkaido against plan to deploy long-range glide missiles"},
    {"date": "5 DEC", "region": "MARKETS", "field": "ECONOMY", "headline": "US November payrolls fall by 6,000 in shock print before Fed's December decision"},
    {"date": "5 DEC", "region": "AFRICA", "field": "POLITICS", "headline": "Gambians vote with marbles as Barrow seeks third term against Darboe"},
    {"date": "5 DEC", "region": "MEAST", "field": "POLITICS", "headline": "Doha Forum closes with leaders voicing frustration over volatile Iran war"},
    {"date": "5 DEC", "region": "UKRAINE", "field": "POLITICS", "headline": "Kremlin wants Europeans to clarify their position on Ukraine talks"},
    {"date": "5 DEC", "region": "UN", "field": "POLITICS", "headline": "Guterres says Iran may reopen Hormuz if US accepts its nuclear rights"},
    {"date": "5 DEC", "region": "AFRICA", "field": "POLITICS", "headline": "US leads calls for Rwanda to withdraw troops from eastern DR Congo"},
    {"date": "5 DEC", "region": "AFRICA", "field": "DISASTER", "headline": "Migrant boat capsizes off Tunisia leaving at least 23 dead"},
    {"date": "5 DEC", "region": "USA", "field": "TECH", "headline": "OpenAI and Anthropic say model-found crypto flaws prompted US encryption warning"},
    {"date": "5 DEC", "region": "SPACE", "field": "SPACE", "headline": "Gaia unveils two-billion-star map of our galaxy and beyond"},
    {"date": "5 DEC", "region": "INDIA", "field": "ECONOMY", "headline": "RBI surprises with half-point rate hike as inflation risks mount"},
    {"date": "5 DEC", "region": "LATAM", "field": "ECONOMY", "headline": "Brazilian real rallies as US jobs data fuels Latin American currency gains"},
    {"date": "5 DEC", "region": "USA", "field": "ECONOMY", "headline": "Fed's December rate hike looks almost certain after weak payrolls report"},
    {"date": "5 DEC", "region": "MEAST", "field": "DEFENCE", "headline": "US F-16 goes down near Strait of Hormuz; pilot rescued after ejection"},
    {"date": "5 DEC", "region": "SAUDI", "field": "CONFLICT", "headline": "Houthis target Riyadh for third consecutive night, Saudi coalition says"},
    {"date": "5 DEC", "region": "USA", "field": "ECONOMY", "headline": "Goldman Sachs cuts Coinbase target for third time since October"},
]


def _font(size, bold=False):
    names = ("DejaVuSans-Bold.ttf", "DejaVuSans.ttf") if bold else ("DejaVuSans.ttf",)
    locations = ("/usr/share/fonts/truetype/dejavu", "/usr/share/fonts/dejavu")
    for location in locations:
        for name in names:
            path = Path(location) / name
            if path.is_file():
                return ImageFont.truetype(str(path), size)
    try:
        return ImageFont.load_default(size=size)
    except TypeError:
        return ImageFont.load_default()


def _wrap_headline(draw, text, font, max_width):
    words = text.split()
    lines = []
    current = ""
    for word_index, word in enumerate(words):
        candidate = f"{current} {word}".strip()
        if draw.textlength(candidate, font=font) <= max_width:
            current = candidate
            continue
        if current:
            lines.append(current)
            current = ""
        if draw.textlength(word, font=font) <= max_width:
            current = word
        else:
            # Keep even an unbreakably long token visible by ellipsizing it.
            shortened = word
            while shortened and draw.textlength(shortened + "…", font=font) > max_width:
                shortened = shortened[:-1]
            lines.append(shortened + "…")

    if current:
        lines.append(current)

    ellipsized = bool(lines and lines[-1].endswith("…"))
    if len(lines) > 2:
        lines = lines[:2]
        final = lines[1]
        ellipsized = True
        while final and draw.textlength(final + "…", font=font) > max_width:
            final = final[:-1].rstrip()
        lines[1] = final + "…"
    return lines, ellipsized


def render(output_path=None):
    """Draw all 49 stories and save an optimized, deterministic PNG."""
    output_path = Path(output_path) if output_path else Path(__file__).resolve().with_name("entry.png")
    image = Image.new("RGB", (WIDTH, HEIGHT), BACKGROUND)
    draw = ImageDraw.Draw(image)
    title_font = _font(40, bold=True)
    date_font = _font(22, bold=True)
    subtitle_font = _font(14)
    chip_font = _font(9, bold=True)
    headline_font = _font(12)
    footer_font = _font(11)

    draw.text((14, 12), "WORLD NEWS", font=title_font, fill=TEXT)
    date_text = "Monday, 7 December 2026"
    date_width = draw.textlength(date_text, font=date_font)
    draw.text((WIDTH - 14 - date_width, 23), date_text, font=date_font, fill=TEXT)
    draw.text((15, 58), "The day in 49 stories", font=subtitle_font, fill=MUTED)
    draw.rectangle((14, 88, WIDTH - 14, 90), fill=RED)

    margin_x = 14
    grid_top = 104
    col_width = 332
    row_height = 52
    grid_bottom = grid_top + 17 * row_height
    assert len(STORIES) == 49
    assert grid_bottom <= 996, "story grid overlaps the footer"
    ellipsized_count = 0
    wrapped_story_count = 0

    for index, story in enumerate(STORIES):
        column = index % 3
        row = index // 3
        x = margin_x + column * col_width
        y = grid_top + row * row_height
        right = x + col_width
        bottom = y + row_height
        if row % 2:
            draw.rectangle((x, y, right - 1, bottom - 1), fill=(19, 24, 29))
        draw.rectangle((x, y, right - 1, bottom - 1), outline=GRID, width=1)

        date_color = {"7 DEC": RED, "6 DEC": AMBER, "5 DEC": BLUEGRAY}[story["date"]]
        chip_y = y + 5
        chip_x = x + 6
        for label, color in ((story["date"], date_color), (story["region"], CHIP_BG), (story["field"], CHIP_BG)):
            label_width = draw.textlength(label, font=chip_font)
            chip_width = int(label_width + 8)
            draw.rounded_rectangle((chip_x, chip_y, chip_x + chip_width, chip_y + 14), radius=3, fill=color)
            draw.text((chip_x + 4, chip_y + 2), label, font=chip_font, fill=CHIP_TEXT)
            chip_x += chip_width + 5

        lines, was_ellipsized = _wrap_headline(draw, story["headline"], headline_font, col_width - 12)
        ellipsized_count += int(was_ellipsized)
        assert 1 <= len(lines) <= 2, f"headline did not fit in two lines: {story['headline']}"
        assert all(draw.textlength(line, font=headline_font) <= col_width - 12 for line in lines), (
            f"headline overflowed its cell: {story['headline']}"
        )
        if len(lines) == 2:
            wrapped_story_count += 1
        for line_index, line in enumerate(lines):
            line_y = y + 23 + line_index * 14
            line_bbox = headline_font.getbbox(line)
            line_bottom = line_y + line_bbox[3] - line_bbox[1]
            assert line_bottom <= bottom - 2, f"headline clipped: {story['headline']}"
            draw.text((x + 6, line_y), line, font=headline_font, fill=TEXT)
            ink = image.crop((x + 6, line_y, right - 6, line_bottom)).getbbox()
            assert ink is not None, f"headline line has no visible ink: {story['headline']}"

    footer = "make.fun · picture of the day · 7 December 2026"
    footer_width = draw.textlength(footer, font=footer_font)
    draw.text(((WIDTH - footer_width) / 2, 1000), footer, font=footer_font, fill=MUTED)

    assert grid_bottom == 988
    assert Counter(item["date"] for item in STORIES) == {"7 DEC": 14, "6 DEC": 20, "5 DEC": 15}
    image.save(output_path, format="PNG", optimize=True)
    return {
        "story_count": len(STORIES),
        "date_counts": dict(Counter(item["date"] for item in STORIES)),
        "wrapped_story_count": wrapped_story_count,
        "ellipsized_count": ellipsized_count,
    }


if __name__ == "__main__":
    result = render()
    print(f"Rendered {result['story_count']} stories; ellipsized headlines: {result['ellipsized_count']}")
