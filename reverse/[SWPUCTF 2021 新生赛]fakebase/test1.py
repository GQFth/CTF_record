s_box = 'qwertyuiopasdfghjkzxcvb123456#$'
s = 'u#k4ggia61egegzjuqz12jhfspfkay'

def n2s(n):
    # 将整数转换为字节串
    if n == 0:
        return b'\x00'
    result = []
    while n > 0:
        result.append(n & 0xFF)  # 取低 8 位
        n >>= 8
    return bytes(reversed(result))

for k in range(5):
    b1 = k
    for i in s[::-1]:
        b1 = b1 * 31 + s_box.index(i)
    print(n2s(int(b1)))