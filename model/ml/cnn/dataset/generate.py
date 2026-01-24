import os
import random
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from concurrent.futures import ProcessPoolExecutor

CHARS = "0123456789+-=/()*.,x"
HIGH_RES = 128
FINAL_SIZE = 28
PADDING_RATIO = 0.05

char_to_label = {char: char for char in CHARS}

char_to_label['*'] = 'mul_dot'
char_to_label['.'] = 'mul_dot'
char_to_label['x'] = 'mul_x'
char_to_label['/'] = 'slash'

FONT_DIR = os.path.join(os.path.dirname(__file__), "fonts")
FONTS = [
    ImageFont.truetype(os.path.join(FONT_DIR, f), size=64)
    for f in os.listdir(FONT_DIR)
    if f.lower().endswith((".ttf", ".otf"))
]

def render_char_highres(ch, font):
    bbox = font.getbbox(ch)
    w, h = bbox[2] - bbox[0], bbox[3] - bbox[1]
    
    size = HIGH_RES+int(max(h, w)*1.1)
    img = Image.new("L", (size, size), 0)
    draw = ImageDraw.Draw(img)

    delta_pos = int(0.3*HIGH_RES)
    x = (size - w) // 2 + random.randint(-delta_pos, delta_pos)
    y = (size - h) // 2 + random.randint(-delta_pos, delta_pos)

    draw.text((x, y), ch, 255, font=font)

    angle = random.uniform(-45, 45)
    img = img.rotate(angle, fillcolor=0)

    return img

def apply_noise(img):
    if random.random() < 0.8:
        img = img.filter(ImageFilter.GaussianBlur(random.uniform(0.5, 1.5)))

    arr = np.array(img).astype(np.float32)

    if random.random() < 0.7:
        noise = np.random.normal(0, 12, arr.shape)
        arr += noise

    arr = np.clip(arr, 0, 255).astype(np.uint8)
    return Image.fromarray(arr)

def crop_with_contour(img):
    arr = np.array(img)

    _, thresh = cv2.threshold(arr, 10, 255, cv2.THRESH_BINARY)
    contours, _ = cv2.findContours(
        thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
    )

    if not contours:
        return img

    cnt = max(contours, key=cv2.contourArea)
    x, y, w, h = cv2.boundingRect(cnt)

    return Image.fromarray(arr[y:y+h, x:x+w])

def pad_to_square(img):
    w, h = img.size
    size = max(w, h)
    pad = int(size * PADDING_RATIO)

    square = Image.new("L", (size + pad, size + pad), 0)
    square.paste(img, ((size + pad - w) // 2, (size + pad - h) // 2))
    return square

def generate_char_image(ch):
    font = random.choice(FONTS)

    img = render_char_highres(ch, font)
    img = apply_noise(img)
    img = crop_with_contour(img)
    img = pad_to_square(img)

    return img.resize((FINAL_SIZE, FINAL_SIZE), Image.Resampling.LANCZOS)

def generate_one(args):
    ch, label, i, out_dir = args
    img = generate_char_image(ch)
    img.save(
        os.path.join(out_dir, f"{label}!-!{i}.png"), # !-! marker pentru functia split pentru a extrage label-ul din numele fisierului
        format="PNG",
        compress_level=1
    )

def generate_dataset(out_dir, images_per_char=1000):
    os.makedirs(out_dir, exist_ok=True)

    tasks = []
    for ch in CHARS:
        label = char_to_label[ch]
        for i in range(images_per_char):
            tasks.append((ch, label, i, out_dir))

    with ProcessPoolExecutor() as ex:
        ex.map(generate_one, tasks)

if __name__ == "__main__":
    generate_dataset(os.path.join(os.path.dirname(__file__), "generated"), images_per_char=15000)
