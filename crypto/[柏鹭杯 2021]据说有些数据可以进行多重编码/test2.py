from base64 import b64decode

def caesar_decode(text, shift):
    """凯撒解密，支持bytes和str"""
    if isinstance(text, bytes):
        text = text.decode('latin-1')  # 保持所有字节可逆
    
    result = []
    for ch in text:
        if 'a' <= ch <= 'z':
            result.append(chr((ord(ch) - ord('a') - shift) % 26 + ord('a')))
        elif 'A' <= ch <= 'Z':
            result.append(chr((ord(ch) - ord('A') - shift) % 26 + ord('A')))
        else:
            result.append(ch)
    
    return ''.join(result).encode('latin-1')

# 原始代码
s = b'tYyWjYUkGeKtveuSZkrwIBbvhFxtioEFCBJhIyTNoaF=='

weight = [[26,45,16,56,17],
          [8,20,38,12,72,42,3,6],
          [10,62,12,59,3,38,51,45,4,14,41,13],
          [41,43,22,54,12,42,33,51,8],
          [16,43,31,3,54,12,33,15,59]]

weight_2 = sum(weight, [])  # 展平为一维列表

# XOR操作（循环使用weight_2）
b = bytes([x ^ y for x, y in zip(s, weight_2 * (len(s) // len(weight_2) + 1))])

# 枚举所有凯撒移位（0-25）
for i in range(26):
    decoded = caesar_decode(b, i)
    if decoded.startswith(b'flag'):
        print(f"Shift {i}: {decoded.decode()}")