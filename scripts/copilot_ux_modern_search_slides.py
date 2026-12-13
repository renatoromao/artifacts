"""Copilot UX Modern Search (PnP Modern Search vs Copilot) - Instagram tweet-card carousel (PT).
Original: Copilot Studio spending policies in the Microsoft 365 admin center (public preview).
Tweet-card carousels: Instagram (PT, own masked screenshots + 1 official image) and X (EN, official blog images only).
Usage: python copilot_studio_spending_limits_slides.py <frames_dir> <blog_img_dir>"""
import sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = "/home/claude/artifacts"
FR = sys.argv[1]
F = "/usr/share/fonts/opentype/inter/"
def font(w, s): return ImageFont.truetype(F + f"Inter-{w}.otf", s)

def rounded(img, r=24, border=(226, 232, 240)):
    m = Image.new("L", img.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, img.width - 1, img.height - 1), r, fill=255)
    out = Image.new("RGBA", img.size, (0, 0, 0, 0)); out.paste(img, (0, 0), m)
    ImageDraw.Draw(out).rounded_rectangle((0, 0, img.width - 1, img.height - 1), r, outline=border, width=2)
    return out

def tweet_slide(header, paras, img, path, src=None):
    W, H, M = 1080, 1350, 64
    im = Image.new("RGB", (W, H), "white"); im.paste(header, (0, 0)); d = ImageDraw.Draw(im)
    y = 228
    for txt in paras:
        bold = txt.startswith("**"); txt = txt.strip("*")
        f = font("Bold" if bold else "Regular", 44)
        line = ""
        for w in txt.split():
            t = (line + " " + w).strip()
            if d.textlength(t, font=f) > W - 2 * M: d.text((M, y), line, font=f, fill=(15, 20, 25)); y += 58; line = w
            else: line = t
        d.text((M, y), line, font=f, fill=(15, 20, 25)); y += 58 + 24
    y += 6
    avail_h = H - y - (80 if src else 50); avail_w = W - 2 * M
    r = min(avail_w / img.width, avail_h / img.height, 1.6)
    pic = img.convert("RGB").resize((int(img.width * r), int(img.height * r)), Image.LANCZOS)
    x = M + (avail_w - pic.width) // 2
    p = rounded(pic); im.paste(p, (x, y), p)
    if src: d.text((M, y + pic.height + 14), src, font=font("Regular", 26), fill=(110, 118, 125))
    im.save(path, quality=92)

def fr(n, box): return Image.open(f"{FR}/{n}.png").convert("RGB").crop(box)

def light_scene(card, W=948, H=620, M=40):
    glow = Image.new("RGB", (W, H), "white"); g = ImageDraw.Draw(glow)
    g.ellipse((W - 520, -420, W + 380, 380), fill=(214, 230, 255))
    g.ellipse((-460, H - 300, 360, H + 380), fill=(232, 240, 255))
    im = glow.filter(ImageFilter.GaussianBlur(120))
    r = (W - 2 * M) / card.width
    c = card.resize((W - 2 * M, int(card.height * r)), Image.LANCZOS)
    y = (H - c.height) // 2
    sh = Image.new("RGBA", (c.width + 120, c.height + 120), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((60, 76, c.width + 60, c.height + 70), 24, fill=(0, 60, 160, 60))
    sh = sh.filter(ImageFilter.GaussianBlur(24)); im.paste(sh, (M - 60, y - 60), sh)
    t = rounded(c, border=(203, 213, 225)); im.paste(t, (M, y), t)
    return im


HOOK = fr("s06", (1172, 96, 2924, 1000))
ASK = fr("s04", (800, 200, 2380, 1170))
SPLIT = fr("s06", (140, 96, 2924, 1250))
FILTER = fr("s07", (1172, 190, 2924, 1472))
M365 = fr("m06", (110, 0, 2300, 1250))

IG = [
 (["**PnP Modern Search, agora dentro do Copilot.**",
   "Criei o Copilot UX Modern Search: a experiência de busca do SharePoint no Microsoft 365 Copilot e no Teams."], light_scene(HOOK), None),
 (["Perguntei em inglês: \"Show me TEST Word documents\".",
   "**Ele montou a busca e o filtro sozinho: DOCX, 128 resultados, direto no chat.**"], ASK, None),
 (["No PnP Modern Search, as pessoas vão até uma página do SharePoint para buscar.",
   "**Aqui, \"See all and filter\" abre a experiência completa ao lado do chat.**"], SPLIT, None),
 (["Abas Documents, People e Sites. Filtros de tipo, autor e data, lista ou tabela, ordenação.",
   "**Um clique no autor: de 126 para 24 resultados.**"], FILTER, None),
 (["No M365 Copilot também: \"Find TEST files from Graydon Pamela\" já chega com o filtro de autor.",
   "É um MVP. Sugestões são muito bem-vindas!",
   "**Comenta SEARCH que eu te mando o link no direct!**"], M365, None),
]
SLUG = "2026-12-13-copilot-ux-modern-search"
HDR = Image.open(f"{ROOT}/instagram/2026-11-18-cowork-subagents/slide1.jpg").crop((0, 0, 1080, 205))
out = f"{ROOT}/instagram/{SLUG}"; os.makedirs(out, exist_ok=True)
for i, (paras, img, src) in enumerate(IG, 1):
    tweet_slide(HDR, paras, img, f"{out}/slide{i}.jpg", src)
print("ok")
