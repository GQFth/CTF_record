import base64
import urllib.parse

key = "HereIsFlagggg"
enc = "%C2%A6n%C2%87Y%1Ag%3F%C2%A01.%C2%9C%C3%B7%C3%8A%02%C3%80%C2%92W%C3%8C%C3%BA"

enc = urllib.parse.unquote(enc)
print(enc)

# enc = base64.b64encode(enc.encode('utf-8')).decode()
# print(enc)


def r4c(flag, key):
    s_box = list(range(256))
    j = 0

    for i in range(256):
        j = (j + s_box[i] + ord(key[i % len(key)])) % 256
        s_box[i], s_box[j] = s_box[j], s_box[i]
    
    res = []
    i = j = 0

    for s in flag:
        i = (i + 1) % 256
        j = (j + s_box[i]) % 256
        s_box[i], s_box[j] = s_box[j], s_box[i]
        t = (s_box[i] + s_box[j]) % 256
        k = s_box[t]
        res.append(chr(ord(s) ^ k))
    
    return "".join(res)

ans = r4c(enc, key)
print(f'ans = {ans}')