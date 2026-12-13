from Crypto.Util.number import *
with open(r'E:\ctf\crypto\[网鼎杯 2022 玄武组]crypto557\output.txt', 'r') as f:
    f = f.readlines()

enc = []
p = []
for i in range(0, len(f), 2):
    p.append(int(f[i][4:]))
    x = f[i + 1][7: -2].split(',')
    y = []
    for j in range(len(x)):
        y.append(int(x[j]))
    enc.append(y)

def le(x, p):
    a = pow(x, (p - 1) // 2, p)
    return 0 if a == 1 else 1

w = []
for j in range(len(p)):
    pd = []
    for i in range(len(enc[0])):
        pd.append(le(enc[j][i], p[j]))
    if pd.count(0) >= len(enc[0]) * 0.6:
        w.append(j)

for i in w:
    l = []
    for j in range(len(enc[i])):
        l.append(le(enc[i][j], p[i]))
    m = l if i == w[0] else [x | y for x, y in zip(m, l)]

m.reverse()
for i in range(len(m)):
    m[i] = str(m[i] ^ 1)
ans = ''.join(m)
print(long_to_bytes(int(ans, 2)))