import base64
file_ = r"E:\ctf\CTF2\MISC\[SWPU2019]神奇的二维码\神奇的二维码\task.txt"
with open(file_, 'r') as fp:
    data = fp.read().strip()

n = 0
while 1:
    try:
        f = base64.b64decode(data).decode()
        n += 1
        data = f
        print(f"第 {n} 次解码, 此时密文长度为: {len(data)}")
    except:
        print(f"Base64解码了{n}次, result: \n{f}")
        exit(0)

