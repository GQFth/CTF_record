with open(r"E:\ctf\CTF2\MISC\梅花香之苦寒来\1\梅花香之苦寒来\1.txt", 'r') as f:
    data_ = f.read()

''' 转二进制失败
data_ = list(data_)
ans = ""
while data_:
    ans += ('1' if ''.join(data_[:6]) == "28372c" else '0')
    data_ = data_[6:]
'''
res = ''
for i in range(0, len(data_), 2):
    ans = '0x' + data_[i] + data_[i + 1]
    ans = int(ans, 16)
    res += chr(ans)
with open(r'E:\ctf\CTF2\MISC\梅花香之苦寒来\1\梅花香之苦寒来\2.txt', 'w') as f:
    f.write(res)

