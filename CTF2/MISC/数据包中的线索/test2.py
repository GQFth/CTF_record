import base64
s = open(r"E:\ctf\CTF2\MISC\数据包中的线索\fenxi.php").read().strip()
open("1.webp", 'wb').write(base64.b64decode(s))