with open(r"E:\ctf\CTF2\MISC\[GXYCTF2019]gakki\flag.txt", 'r') as f:
    data_ = list(f.read().strip())

cnt = dict()
for c in data_:
    cnt[c] = cnt.get(c, 0) + 1

cnt = sorted(cnt.items(), key = lambda a: a[1], reverse = True)
for i, j in cnt:
    print(i, end = '')