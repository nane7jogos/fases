# Gera os ícones PNG do FASES (preto e branco + faixas coloridas) e a imagem de compartilhamento.
# Uso: python3 gerar-icones.py [pasta-de-saida]
import sys
from PIL import Image, ImageDraw, ImageFont

CORES = [("L", "#00963f", "#ffffff"), ("6", "#e6007e", "#ffffff"), ("10", "#009fe3", "#ffffff"),
         ("12", "#ffcc00", "#000000"), ("14", "#f39200", "#ffffff"), ("16", "#e30613", "#ffffff"),
         ("18", "#000000", "#ffffff")]
SAIDA = sys.argv[1] if len(sys.argv) > 1 else "."


def fonte(tam):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]:
        try:
            return ImageFont.truetype(p, tam)
        except Exception:
            pass
    return ImageFont.load_default()


def icone(tam, maskable=False):
    img = Image.new("RGB", (tam, tam), "#000000")
    d = ImageDraw.Draw(img)
    margem = int(tam * 0.22) if maskable else int(tam * 0.06)
    f = fonte(int(tam * 0.52))
    d.text((tam / 2, tam * 0.36), "F", font=f, fill="#ffffff", anchor="mm")
    n = len(CORES)
    larg = tam - 2 * margem
    passo = larg / n
    q = int(passo * 0.86)
    y = int(tam * 0.70)
    for i, (rot, cor, txt) in enumerate(CORES):
        x = int(margem + i * passo + (passo - q) / 2)
        d.rounded_rectangle([x, y, x + q, y + q], radius=int(q * 0.22), fill=cor,
                            outline=("#8a8a8a" if rot == "18" else cor), width=max(2, int(q * 0.05)))
        ff = fonte(int(q * 0.52))
        d.text((x + q / 2, y + q / 2), rot, font=ff, fill=txt, anchor="mm")
    return img


icone(192).save(f"{SAIDA}/icon-192.png")
icone(512).save(f"{SAIDA}/icon-512.png")
icone(512, maskable=True).save(f"{SAIDA}/icon-maskable-512.png")

img = Image.new("RGB", (1200, 630), "#000000")
d = ImageDraw.Draw(img)
f = fonte(190)
d.text((600, 230), "FASES", font=f, fill="#ffffff", anchor="mm")
n = len(CORES)
q = 120
passo = 140
x0 = (1200 - (n - 1) * passo - q) // 2
y = 400
for i, (rot, cor, txt) in enumerate(CORES):
    x = x0 + i * passo
    d.rounded_rectangle([x, y, x + q, y + q], radius=26, fill=cor,
                        outline=("#8a8a8a" if rot == "18" else cor), width=4)
    ff = fonte(58)
    d.text((x + q / 2, y + q / 2), rot, font=ff, fill=txt, anchor="mm")
img.save(f"{SAIDA}/share.png")
print("icones gerados em", SAIDA)
