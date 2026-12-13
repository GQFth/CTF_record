from Crypto.Util.number import *

s = "781612443113954655886887407898899451044114412011257135914071455155316031651170318041861191719652013207021272183228423832485254125932643269827992924"

flag = 'N'
last = ord('N')
pos = 2

while pos < len(s):
    for l in range(2, 6):
        chunk = s[pos : pos + l]
        if not chunk: break

        now = int(chunk)
        diff = now - last
        if 32 <= diff <= 127:
            flag += chr(diff)
            last = now
            pos += l
            break
print(flag)