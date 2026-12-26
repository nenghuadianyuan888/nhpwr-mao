# -*- coding: utf-8 -*-
"""准备网站图片素材：裁去透明边、统一输出 WebP；生成二维码、背景图与 OG 封面。"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(BASE)
SRC = os.path.join(BASE, 'assets_src')
IMG = os.path.join(ROOT, 'assets', 'img')

CJK_BOLD = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
CJK_REG = '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'


def out(rel):
    p = os.path.join(IMG, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    return p


def trim_alpha(im, pad_ratio=0.05):
    im = im.convert('RGBA')
    alpha = im.getchannel('A')
    bbox = alpha.point(lambda a: 255 if a > 10 else 0).getbbox()
    if not bbox:
        return im
    im = im.crop(bbox)
    pad = int(max(im.size) * pad_ratio)
    canvas = Image.new('RGBA', (im.width + pad * 2, im.height + pad * 2), (0, 0, 0, 0))
    canvas.alpha_composite(im, (pad, pad))
    return canvas


def product(src, dst, max_side=1200):
    im = Image.open(os.path.join(SRC, src)).convert('RGBA')
    im = trim_alpha(im)
    im.thumbnail((max_side, max_side), Image.LANCZOS)
    p = out('products/' + dst)
    im.save(p, 'WEBP', quality=90, method=6)
    print('product', dst, im.size, os.path.getsize(p) // 1024, 'KB')


def scene(src, dst, width=1600, quality=84):
    im = Image.open(os.path.join(SRC, src)).convert('RGB')
    if im.width > width:
        h = round(im.height * width / im.width)
        im = im.resize((width, h), Image.LANCZOS)
    p = out('scenes/' + dst)
    im.save(p, 'WEBP' if dst.endswith('.webp') else 'JPEG', quality=quality, method=5)
    print('scene', dst, im.size, os.path.getsize(p) // 1024, 'KB')


def bg(src, dst, size, quality=84):
    im = Image.open(os.path.join(SRC, src)).convert('RGB')
    tw, th = size
    scale = max(tw / im.width, th / im.height)
    im = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
    left = (im.width - tw) // 2
    top = (im.height - th) // 2
    im = im.crop((left, top, left + tw, top + th))
    p = out('bg/' + dst)
    im.save(p, 'JPEG', quality=quality, optimize=True, progressive=True)
    print('bg', dst, im.size, os.path.getsize(p) // 1024, 'KB')
    return im


def main():
    products = {
        'image76.png': 'lab.webp',
        'image62.png': 'production.webp',
        'image111.png': 'high-power.webp',
        'image10.png': 'bipolar.webp',
        'image2.png': 'turnkey.webp',
        'image34.png': 'custom.webp',
        'image45.png': 'model-20.webp',
        'image100.png': 'model-50.webp',
    }
    for s, d in products.items():
        product(s, d)
    product('image62.png', 'model-30.webp')
    product('image111.png', 'model-100.webp')

    scene('image35.png', 'scene-cabinet.webp', 1400)
    scene('image93.jpeg', 'scene-row.webp', 1800)
    scene('image94.png', 'scene-montage.webp', 1800)
    scene('image65.png', 'scene-workshop.webp', 1200)

    # 微信客服二维码（保持 PNG 无损，便于扫码）
    qr = Image.open(os.path.join(SRC, 'image1.jpeg')).convert('RGB')
    qr.thumbnail((480, 480), Image.LANCZOS)
    qp = out('wechat-qr.png')
    qr.save(qp, 'PNG', optimize=True)
    print('qr', qr.size, os.path.getsize(qp) // 1024, 'KB')

    hero1 = bg('hero1.png', 'bg-hero-1.jpg', (1920, 1080))
    hero2 = bg('hero2.png', 'bg-hero-2.jpg', (1920, 1080))
    bg('banner.png', 'bg-banner.jpg', (1920, 640))
    ab = hero1.resize((1920, 900), Image.LANCZOS).filter(ImageFilter.GaussianBlur(2))
    ab.save(out('bg/bg-about.jpg'), 'JPEG', quality=82, optimize=True, progressive=True)

    # ---------- OG 封面 1200x630 ----------
    W, H = 1200, 630
    canvas = hero1.resize((W, H + 40), Image.LANCZOS).crop((0, 20, W, H + 20)).convert('RGBA')
    overlay = Image.new('RGBA', (W, H), (6, 24, 52, 150))
    # 左侧更暗，便于压字
    grad = Image.new('L', (W, 1))
    for x in range(W):
        grad.putpixel((x, 0), int(205 - 140 * min(1, x / 760)))
    grad = grad.resize((W, H))
    dark = Image.new('RGBA', (W, H), (5, 22, 48, 255))
    dark.putalpha(grad)
    canvas.alpha_composite(dark)
    canvas.alpha_composite(overlay)

    # 右侧两台设备
    p1 = Image.open(os.path.join(IMG, 'products/high-power.webp')).convert('RGBA')
    p1.thumbnail((430, 480), Image.LANCZOS)
    canvas.alpha_composite(p1, (W - p1.width - 48, H - p1.height - 10))
    p2 = Image.open(os.path.join(IMG, 'products/turnkey.webp')).convert('RGBA')
    p2.thumbnail((330, 330), Image.LANCZOS)
    canvas.alpha_composite(p2, (W - p1.width - p2.width - 34, H - p2.height - 22))

    d = ImageDraw.Draw(canvas)
    f_title = ImageFont.truetype(CJK_BOLD, 78)
    f_sub = ImageFont.truetype(CJK_REG, 30)
    f_kick = ImageFont.truetype(CJK_BOLD, 24)
    f_brand = ImageFont.truetype(CJK_BOLD, 34)
    d.text((64, 70), 'NH POWER  |  济南能华机电', font=f_brand, fill=(255, 255, 255, 235))
    d.text((64, 142), 'MICRO-ARC OXIDATION', font=ImageFont.truetype(CJK_BOLD, 22), fill=(125, 196, 255, 255))
    d.text((64, 196), '微弧氧化电源', font=f_title, fill=(255, 255, 255, 255))
    d.text((66, 306), '铝 · 镁 · 钛合金表面处理电源解决方案', font=f_sub, fill=(225, 238, 252, 255))
    d.text((66, 372), '实验室研发  /  标准生产  /  大功率产线  /  双极性脉冲定制', font=ImageFont.truetype(CJK_REG, 24), fill=(190, 214, 240, 255))
    # 左下标签
    tags = ['NHWYDM 系列', '20–300kW', '正负脉冲独立可调', '非标定制']
    x = 64
    for t in tags:
        f = ImageFont.truetype(CJK_REG, 22)
        tw = d.textlength(t, font=f)
        d.rounded_rectangle((x, 470, x + tw + 36, 520), radius=25, outline=(110, 180, 245, 220), width=2, fill=(12, 48, 96, 130))
        d.text((x + 18, 481), t, font=f, fill=(230, 242, 255, 255))
        x += tw + 50
    d.text((64, 566), 'www.mao.nhpwr.com', font=ImageFont.truetype(CJK_REG, 22), fill=(160, 192, 228, 255))
    canvas.convert('RGB').save(out('og-cover.jpg'), 'JPEG', quality=86, optimize=True, progressive=True)
    print('og-cover saved')


if __name__ == '__main__':
    main()