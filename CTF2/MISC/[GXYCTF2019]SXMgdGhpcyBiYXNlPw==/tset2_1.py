base64_c = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
with open(r"E:\ctf\CTF2\MISC\[GXYCTF2019]SXMgdGhpcyBiYXNlPw==\flag.txt", 'r') as f:
    data_ = f.read()
strs = data_.splitlines()
binstr = ''
for i in strs:
    if i.find("==") > 0:
        temp = bin((base64_c.find(i[-3]) & 15))[2:]
        binstr += '0' * (4 - len(temp)) + temp
    elif i.find("=") > 0:
        temp = bin((base64_c.find(i[-2]) & 3))[2:]
        binstr += '0' * (2 - len(temp)) + temp

res = ""
for i in range(0, len(binstr), 8):
    res += chr(int(binstr[i: i + 8], 2))

print(res)  
print(hex(280))