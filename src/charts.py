"""ParkVision raporundaki iki PNG grafiğini ölçüm tablosundan üret."""
from PIL import Image, ImageDraw, ImageFont

from .occupancy import METHODS

INK = "#142c41"
SOFT = "#456070"
TEAL = "#007469"
ORANGE = "#b1451d"
WHITE = "#ffffff"


def font(size, bold):
    for name in (("DejaVuSans-Bold.ttf", "arialbd.ttf", "Arial Bold.ttf") if bold
                 else ("DejaVuSans.ttf", "arial.ttf", "Arial.ttf")):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    raise OSError("Grafikler için DejaVu Sans veya Arial yazı tipi gerekiyor.")


def draw_charts(folder, data):
    image = Image.new("RGB", (1440, 650), "#f1f5f6")
    pen = ImageDraw.Draw(image)

    def text(x, y, value, size=24, color=INK, bold=False, anchor="lm"):
        pen.text((x, y), str(value), fill=color, font=font(size, bold), anchor=anchor)

    def heading(title, caption):
        text(50, 49, "PARKVISION     /     DOLULUK ANALİZİ", 20, TEAL, True)
        text(48, 109, title, 43, INK, True)
        text(50, 167, caption, 24, SOFT)

    test = data["test", "hybrid"]
    heading("Karmaşıklık matrisleri",
            f"Test kümesi  •  {test['frames']} fotoğraf, {6*test['frames']} karar    /    Satırlar gerçek durumu, sütunlar tahmini gösterir.")
    for i, (key, name) in enumerate(METHODS.items()):
        row = data["test", key]
        x = 48 + 456*i
        pen.rounded_rectangle((x, 216, x+432, 604), 18, WHITE)
        text(x+24, 259, name, 29, INK, True)
        for j, state in enumerate(("Boş", "Dolu")):
            text(x+180+151*j, 317, state, 23, SOFT, anchor="mm")
            text(x+22, 400+118*j, state, 23, SOFT)
        for j, code in enumerate(("tn", "fp", "fn", "tp")):
            a, b = x+108+151*(j%2), 345+118*(j//2)
            correct = code in ("tn", "tp")
            fill = TEAL if correct else ("#ffebdf" if row[code] else "#eef3f5")
            pen.rounded_rectangle((a,b,a+144,b+110), 8, fill)
            color = WHITE if correct else (ORANGE if row[code] else SOFT)
            text(a+72,b+55,row[code],42,color,True,"mm")
    image.save(folder / "confusion_matrix.png")

    image.paste("#f1f5f6", (0,0,1440,650))
    heading("Yöntemlere göre hatalı karar sayısı",
            "Çubuklar yanlış dolu ve yanlış boş kararlarının toplamını gösterir. Kısa çubuk daha az hata demektir.")
    highest = max([1] + [r["fp"]+r["fn"] for r in data.values()])
    for j, (split, name) in enumerate((("dev","Geliştirme"), ("test","Test"))):
        x = 48 + 682*j
        pen.rounded_rectangle((x,216,x+660,604),18,WHITE)
        text(x+25,260,name,30,INK,True)
        text(x+630,260,f'{6*data[split,"hybrid"]["frames"]} karar',22,SOFT,anchor="rm")
        for i, (key, label) in enumerate(METHODS.items()):
            row = data[split,key]
            y = 348+85*i
            errors = row["fp"] + row["fn"]
            text(x+25,y,label,23)
            pen.rounded_rectangle((x+236,y-13,x+558,y+13),6,"#e6eef1")
            if errors:
                pen.rounded_rectangle((x+236,y-13,x+236+322*errors/highest,y+13),6,ORANGE)
            text(x+626,y,errors,28,ORANGE if errors else TEAL,True,"rm")
    image.save(folder / "method_comparison.png")
