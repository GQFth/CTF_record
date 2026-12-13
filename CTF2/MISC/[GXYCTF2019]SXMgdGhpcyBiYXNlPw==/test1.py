import base64

file_ = r"E:\ctf\CTF2\MISC\[GXYCTF2019]SXMgdGhpcyBiYXNlPw==\flag.txt"
with open(file_, 'r') as f:
    data_ = list(f.readlines())

for c in data_:
    print(base64.b64decode(c).decode())
