import hashlib

s = "be9c1"
i = 0
while True:
    s = str(i)
    md5 = hashlib.md5(s.encode()).hexdigest()
    if md5[:5] == s:
        print(f's = {s}\nmd5 = {md5}')
        break
    i += 1
