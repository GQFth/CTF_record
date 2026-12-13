file_ = r"E:\ctf\CTF2\MISC\派大星的烦恼\1.txt"
with open(file_, 'r') as f:
    data_ = f.read().split()

data_ = list(data_)
s = ""
for c in data_:
    s += '0' if c == '22' else '1'

# print(s)
print(len(s))

ans = []
for i in range(0, len(s), 8):
    t = s[i: i + 8][::-1]
    ans.append(int(t, 2))

res = "".join(f'{x:02x}' for x in ans)
# res = "".join(str(hex(x))[2:] for x in ans)
# for x in ans:
#     res += str(hex(x))[2:]
print(res)

print(bytes.fromhex(res).decode())