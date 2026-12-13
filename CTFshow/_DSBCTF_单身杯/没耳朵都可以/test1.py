res = ""
with open(r"E:\ctf\CTFshow\_DSBCTF_单身杯\没耳朵都可以\fox01.mp3", 'rb') as f:
    content = f.read()
    for i, b in enumerate(content):
        if b == 0xFF and content[i + 1] == 0xFB and (content[i + 2] in (0xE0, 0xE2)):
            binstr = "".join(map(lambda b: f"{b:08b}", content[i: i + 4]))
            res += binstr[29]

print(res)


import os
from PIL import Image

def solve(binstr, out_dir, max_width = 1000):
    os.makedirs(out_dir, exist_ok=True)
    length = len(binstr)
    for width in range(1, max_width + 1):
        # 计算高度，向上取整
        height = (length + width - 1) // width
        image = Image.new("1", (width, height))
        pixels = image.load()

        # 填充像素
        for i in range(length):
            x = i % width
            y = i // width
            pixels[x, y] = int(binstr[i])
        # 剩余像素补0
        for i in range(length, height * width):
            x = i % width
            y = i // width
            pixels[x, y] = 0

        image_path = os.path.join(out_dir, f"img_{width}x{height}.png")
        image.save(image_path)
        print(f"Saved image: {image_path}")

solve(res.strip(), "images")

# ctfshow{4c7bdef8-6266-49c2-80ed-c6ceaf5ebf5d}