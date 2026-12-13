
binstr = ""
base64_c = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
strings = open(r"E:\ctf\CTF2\MISC\[ACTF新生赛2020]base64隐写\tmp\ComeOn!.txt").read()
e = strings.splitlines()

for i in e:
    if i.find("==") > 0:
        temp = bin((base64_c.find(i[-3]) & 15))[2:]
        binstr = binstr + '0' * (4 - len(temp)) + temp
    elif i.find("=") > 0:
        temp = bin((base64_c.find(i[-2]) & 3))[2:]
        binstr = binstr + '0' * (2 - len(temp)) + temp

strs = ""
for i in range(0, len(binstr), 8):
    strs = strs + chr(int(binstr[i: i + 8], 2))

print(strs)
print(hex(47))