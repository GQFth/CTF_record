import base64
file_ = r"E:\ctf\CTF2\MISC\[ACTF新生赛2020]base64隐写\tmp\ComeOn!.txt"

with open(file_, 'r') as f:
    data = list(f.readlines())

s = list()
for c in data:
    s.append(base64.b64decode(c.strip()))

for c in s:
    try:
        print(base64.b64decode(c.strip()).decode())
    except:
        print("NO")