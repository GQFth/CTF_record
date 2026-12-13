
with open(r"E:\ctf\CTF2\MISC\梅花香之苦寒来\1\梅花香之苦寒来\1.txt", 'r') as f:
    data_ = f.read()

ans = ""
for i in range(0, len(data_), 2):
    now = ''.join(data_[i: i + 2])
    ans += chr(int(now, 16))

with open(r"E:\ctf\CTF2\MISC\梅花香之苦寒来\1\梅花香之苦寒来\2.txt", 'w') as f:
    f.write(ans)

