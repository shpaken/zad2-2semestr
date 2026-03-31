from PIL import Image, ImageFilter, ImageDraw, ImageFont
import os

def z1():
    try:
        img = Image.open('kot.webp')
        img.show()
        w, h = img.size
        f = img.format
        m = img.mode
        print(f"размер: {w} x {h}")
        print(f"формат: {f}")
        print(f"цвета: {m}")
    except:
        print("ошибка")


def z2():
    try:
        img = Image.open('kot.webp')
        w, h = img.size
        sm = img.resize((w // 3, h // 3))
        sm.save("i.small.jpg")
        mh = img.transpose(Image.FLIP_LEFT_RIGHT)
        mh.save("i.mirrorh.jpg")
        mv = img.transpose(Image.FLIP_TOP_BOTTOM)
        mv.save("i.mirror.jpg")
        print("сохранено")
    except:
        print("ошибка")


def z3():
    if not os.path.exists("filtered"):
        os.mkdir("filtered")
    for i in range(1, 6):
        try:
            img = Image.open(f"{i}.jpg")
            img_f = img.filter(ImageFilter.SHARPEN)
            img_f.save(f"filtered/{i}sharpen.jpg")
            print(f"готово: {i}.jpg")
        except:
            print(f"ошибка")
z1()
z2()
z3()