import math

import qrcode
from PIL import Image, ImageDraw, ImageFilter

url = "https://kael1-alt.github.io/birthday-surprise-ndar/"
qr = qrcode.QRCode(
    version=None,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=10,
    border=4,
)
qr.add_data(url)
qr.make(fit=True)

size = 900
canvas = Image.new("RGB", (size, size), "white")


def heart_points(scale, center_y):
    points = []
    for step in range(720):
        angle = step * math.pi * 2 / 720
        x = 16 * math.sin(angle) ** 3
        y = (
            13 * math.cos(angle)
            - 5 * math.cos(2 * angle)
            - 2 * math.cos(3 * angle)
            - math.cos(4 * angle)
        )
        points.append(
            (
                int(size * 0.5 + x * scale),
                int(center_y - y * scale),
            )
        )
    return points


draw = ImageDraw.Draw(canvas)
outer_mask = Image.new("L", (size, size), 0)
ImageDraw.Draw(outer_mask).polygon(heart_points(23.5, 435), fill=255)
inner_mask = Image.new("L", (size, size), 0)
ImageDraw.Draw(inner_mask).polygon(heart_points(21.3, 435), fill=255)

outer_blur = outer_mask.filter(ImageFilter.GaussianBlur(2))
canvas.paste("#1479C9", (0, 0, size, size), outer_blur)
canvas.paste("white", (0, 0, size, size), inner_mask)

qr_image = qr.make_image(
    fill_color="#1479C9",
    back_color="white",
).convert("RGB")
qr_image = qr_image.resize((680, 680), Image.Resampling.NEAREST)
decorative = Image.new("RGB", (size, size), "white")
decorative.paste(qr_image, ((size - qr_image.width) // 2, 135))
canvas.paste(decorative, (0, 0), inner_mask)

valid_qr = qr.make_image(
    fill_color="#1479C9",
    back_color="white",
).convert("RGB")
valid_qr = valid_qr.resize((370, 370), Image.Resampling.NEAREST)
qr_frame = Image.new("RGB", (410, 410), "white")
qr_frame.paste(valid_qr, (20, 20))
canvas.paste(qr_frame, ((size - qr_frame.width) // 2, 300))

canvas.save("birthday-qr-love-big-blue.png", optimize=True)
print(canvas.size)
