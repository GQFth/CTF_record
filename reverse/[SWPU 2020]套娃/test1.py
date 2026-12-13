import base64

def rc4_crypt(key, data):
    s = list(range(256))
    j = 0
    for i in range(256):
        j = (j + s[i] + key[i % len(key)]) % 256
        s[i], s[j] = s[j], s[i]
    i = j = 0
    result = []
    for byte in data:
        i = (i + 1) % 256
        j = (j + s[i]) % 256
        s[i], s[j] = s[j], s[i]
        k = s[(s[i] + s[j]) % 256]
        result.append(byte ^ k)
    return bytes(result)

if __name__ == "__main__":
    key = b"ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    ciphertext_b64 = "U2FsdGVkX19uI2lzmxYrQ9mc16y7la7qc7VTS8gLaUKa49gzXPclxRXVsRJxWz/p"

    # 解码 Base64
    raw = base64.b64decode(ciphertext_b64)

    # 如果是 OpenSSL 格式，去除 Salted__ 头
    if raw[:8] == b'Salted__':
        salt = raw[8:16]   # 可输出 salt 用于调试
        ciphertext = raw[16:]
        print(f"检测到 OpenSSL 加盐格式，盐值: {salt.hex()}")
    else:
        ciphertext = raw

    plaintext = rc4_crypt(key, ciphertext)
    print("解密结果（字节）:", plaintext)

    # 尝试解码为 utf-8 文本
    try:
        print("解码为文本:", plaintext.decode('utf-8'))
    except UnicodeDecodeError:
        print("解密结果不是可打印文本，已输出原始字节。")