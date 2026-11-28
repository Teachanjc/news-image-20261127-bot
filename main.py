import math
import os
from PIL import Image, ImageDraw, ImageFont

W = 1024
H = 1024
M = 36
PAPER = (247, 242, 231)
INK = (18, 18, 18)
RED = (176, 32, 32)
NAVY = (16, 44, 92)
GOLD = (232, 184, 32)
SLATE = (38, 48, 62)
SAND = (214, 178, 128)
TEAL = (14, 74, 78)
GREY = (90, 96, 104)
LIGHT = (238, 234, 222)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    words = text.split(" ")
    lines = []
    cur = ""
    for w in words:
        trial = w if not cur else cur + " " + w
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, width, fill, leading):
    lines = wrap(draw, text, fnt, width)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def kicker(draw, x, y, label):
    f = font(SANS_B, 15)
    draw.text((x, y), label, font=f, fill=RED)
    return y + 22


def rule(draw, x0, x1, y, width=2):
    draw.line([(x0, y), (x1, y)], fill=INK, width=width)


def star(draw, cx, cy, r, fill):
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.42
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    draw.polygon(pts, fill=fill)


def panel_eu(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=NAVY)
    cx = x + w // 2
    cy = y + h // 2 - 18
    for i in range(12):
        ang = -math.pi / 2 + i * math.pi / 6
        sx = cx + 78 * math.cos(ang)
        sy = cy + 78 * math.sin(ang)
        star(draw, sx, sy, 11, GOLD)
    draw.text((cx, cy - 26), "EU", font=font(SERIF, 44), fill=(255, 255, 255), anchor="mm")
    draw.text((cx, y + h - 34), "NO DEAL IN BRUSSELS", font=font(SANS_B, 19), fill=GOLD, anchor="mm")


def panel_drones(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=SLATE)
    for i in range(14):
        sx = x + 18 + i * 30
        sy = y + 14 + (i * 37) % 52
        draw.ellipse([sx, sy, sx + 5, sy + 5], fill=GOLD)
    for dx, dy in [(70, 34), (210, 18), (330, 44)]:
        bx = x + dx
        by = y + dy
        draw.line([(bx - 16, by), (bx + 16, by)], fill=(220, 220, 220), width=3)
        draw.line([(bx, by - 7), (bx, by + 7)], fill=(220, 220, 220), width=3)
        draw.ellipse([bx - 5, by - 5, bx + 5, by + 5], fill=(220, 220, 220))
    for bx, by, r in [(x + 120, y + h - 52, 22), (x + 300, y + h - 46, 15)]:
        draw.ellipse([bx - r, by - r, bx + r, by - r + 10], fill=(240, 120, 40))
        draw.ellipse([bx - r // 2, by - r // 2, bx + r // 2, by - r // 2 + 6], fill=(250, 200, 60))
    draw.rectangle([x, y + h - 30, x + w, y + h], fill=(20, 26, 34))
    draw.text((x + 14, y + h - 26), "155 DRONES IN ONE NIGHT", font=font(SANS_B, 17), fill=(255, 255, 255))


def panel_gaza(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(196, 120, 58))
    draw.rectangle([x, y + h - 34, x + w, y + h], fill=(120, 74, 40))
    for bx, bw, bh in [(18, 64, 40), (96, 48, 46), (158, 72, 36), (244, 56, 44), (314, 66, 30)]:
        draw.rectangle([x + bx, y + h - 34 - bh, x + bx + bw, y + h - 34], fill=(74, 48, 32))
        for wy in range(2):
            for wx in range(2):
                draw.rectangle([x + bx + 10 + wx * 22, y + h - 34 - bh + 8 + wy * 16, x + bx + 18 + wx * 22, y + h - 34 - bh + 16 + wy * 16], fill=(240, 190, 90))
    for sx, sy, r in [(x + 120, y + 16, 15), (x + 250, y + 10, 19)]:
        draw.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(120, 118, 112))
        draw.ellipse([sx - r // 2, sy - r, sx + r // 2, sy + r // 2], fill=(150, 148, 142))
    draw.text((x + 14, y + h - 30), "DEIR AL-BALAH", font=font(SANS_B, 16), fill=(255, 255, 255))


def panel_gulf(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=TEAL)
    draw.rectangle([x, y + h - 26, x + w, y + h], fill=(8, 40, 44))
    draw.polygon([(x + 40, y + h - 26), (x + 150, y + h - 26), (x + 130, y + 30), (x + 60, y + 30)], fill=(30, 30, 30))
    draw.polygon([(x + 210, y + h - 26), (x + 300, y + h - 26), (x + 285, y + 44), (x + 225, y + 44)], fill=(30, 30, 30))
    for fx, fy in [(x + 95, y + 24), (x + 255, y + 30)]:
        draw.polygon([(fx - 14, fy + 18), (fx, fy - 16), (fx + 14, fy + 18)], fill=(250, 160, 30))
        draw.polygon([(fx - 7, fy + 18), (fx, fy - 4), (fx + 7, fy + 18)], fill=(250, 220, 80))
    draw.ellipse([x + 330, y + 16, x + 372, y + 58], fill=GOLD)
    draw.rectangle([x, y + h - 28, x + w, y + h], fill=(8, 40, 44))
    draw.text((x + 14, y + h - 24), "BRENT NEARS $98", font=font(SANS_B, 16), fill=(255, 255, 255))


def panel_storm(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(74, 84, 96))
    draw.ellipse([x + 30, y + 18, x + 130, y + 62], fill=(210, 214, 220))
    draw.ellipse([x + 90, y + 6, x + 200, y + 52], fill=(228, 232, 236))
    draw.ellipse([x + 170, y + 20, x + 260, y + 62], fill=(210, 214, 220))
    draw.polygon([(x + 308, y + 34), (x + 288, y + 52), (x + 300, y + 52), (x + 282, y + h - 32), (x + 312, y + 48), (x + 298, y + 48), (x + 320, y + 34)], fill=GOLD)
    draw.rectangle([x, y + h - 28, x + w, y + h], fill=(52, 60, 70))
    draw.text((x + 14, y + h - 24), "900,000 HOMES DARK", font=font(SANS_B, 16), fill=(255, 255, 255))


def story(draw, x, y, w, panel, label, headline, body, panel_h, head_size, body_size):
    panel(draw, x, y, w, panel_h)
    yy = y + panel_h + 10
    yy = kicker(draw, x, yy, label)
    yy = text_block(draw, x, yy, headline, font(SERIF, head_size), w, INK, head_size + 6)
    text_block(draw, x, yy + 2, body, font(SANS, body_size), w, (40, 40, 40), body_size + 6)
    return y


def render():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    draw.rectangle([0, 0, W, 34], fill=INK)
    draw.text((M, 8), "FRIDAY 27 NOVEMBER 2026", font=font(SANS_B, 15), fill=(255, 255, 255))
    draw.text((W - M, 8), "WORLD NEWS IN ONE IMAGE", font=font(SANS_B, 15), fill=(255, 255, 255), anchor="ra")
    draw.text((W // 2, 52), "THE WORLD TODAY", font=font(SERIF, 66), fill=INK, anchor="ma")
    rule(draw, M, W - M, 128, 3)
    draw.text((W // 2, 136), "FIVE STORIES THAT DEFINED FRIDAY 27 NOVEMBER 2026", font=font(SANS_B, 15), fill=RED, anchor="ma")
    rule(draw, M, W - M, 162, 2)
    lx = M
    lw = 516
    px = 580
    pw = W - M - px
    yy = 176
    yy = kicker(draw, lx, yy, "EUROPE  |  LEAD STORY")
    yy = text_block(draw, lx, yy, "EU leaders fail to agree €45bn Ukraine loan", font(SERIF, 38), lw, INK, 44)
    yy = text_block(draw, lx, yy + 6, "After more than 12 hours of talks in Brussels, EU leaders ended their summit with no deal on the bloc's 2028-2034 budget and no final decision on a €45 billion loan for Ukraine in 2027. Twenty-four states backed it; the decision waits until December.", font(SANS, 18), lw, (40, 40, 40), 24)
    panel_eu(draw, px, 176, pw, 236)
    rule(draw, M, W - M, 436, 2)
    col_w = (W - 2 * M - 28) // 2
    rx = M + col_w + 28
    story(draw, M, 446, col_w, panel_drones, "UKRAINE  |  WAR", "Russia fires 155 drones overnight; one killed", "Air defences downed 110 drones, but strikes hit 27 locations and one man was killed in Zaporizhzhia. Missiles also hit Kyiv, wounding seven. Trump said he urged Putin to pull back.", 88, 23, 15)
    story(draw, rx, 446, col_w, panel_gaza, "MIDDLE EAST  |  GAZA", "Israeli strikes kill 10 in Gaza", "Hospital officials said ten Palestinians were killed across Gaza, including senior Hamas official Khaled Abu Nada in an apartment strike in Deir al-Balah.", 88, 23, 15)
    rule(draw, M, W - M, 708, 1)
    story(draw, M, 720, col_w, panel_gulf, "THE GULF  |  OIL", "Houthi strike hits Aramco refinery", "A Houthi strike on Aramco's Jazan refinery killed one Nepali worker. Near Hormuz a tanker hit a mine; Brent rose towards $98.", 66, 22, 15)
    story(draw, rx, 720, col_w, panel_storm, "UNITED STATES  |  WEATHER", "Storms cut power to 900,000 homes", "Severe storms on both US coasts left nearly 900,000 customers without power and cancelled hundreds of flights.", 66, 22, 15)
    rule(draw, M, W - M, 908, 2)
    draw.text((M, 918), "ALSO TODAY", font=font(SANS_B, 16), fill=RED)
    items_left = ["China stocks jump 3.7% — biggest gain in two years", "New Zealand parliament deadlocked, 65 of 130 seats", "UN warns hunger will worsen in 16 hotspots", "Spain votes on Sunday; Vox eyes gains"]
    items_right = ["Congo Ebola outbreak passes 12,000 cases", "Karachi building collapse kills 7; 14 missing", "Cairo tanker fire kills 31"]
    ay = 944
    for item in items_left:
        draw.text((M, ay), "•  " + item, font=font(SANS, 15), fill=INK)
        ay += 20
    ay = 944
    for item in items_right:
        draw.text((rx, ay), "•  " + item, font=font(SANS, 15), fill=INK)
        ay += 20
    return img


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    img = render()
    img.save(path, format="PNG", optimize=True)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
