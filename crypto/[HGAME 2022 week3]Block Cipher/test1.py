from pwn import *
iv = b'Up\x14\x98r\x14%\xb9'
key = b'\r\xe8\xb86\x9c33^'
parts = [b'0\xff\xcd\xc3\x8b\\T\x8b', b'RT\x1e\x89t&\x17\xbd', b'\x1a\xee\x8d\xd6\x9b>w\x8c', b'9CT\xb3^pF\xd0']

def decrypt(pre, cur, key):
    return xor(xor(pre, cur), key)

ans = []
for i in range(len(parts)):
    pre = iv if i == 0 else parts[i - 1]
    cur = parts[i]
    ans.append(decrypt(pre, cur, key))
print(b''.join(ans))