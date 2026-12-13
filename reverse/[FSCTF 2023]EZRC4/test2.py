def rc4_decrypt(ciphertext, key):
    s = list(range(256))
    j = 0
    for i in range(256):
        j = (j +  s[i] + key[i % len(key)]) % 256
        s[i], s[j] = s[j], s[i]

    i = j = 0
    plaintext = []
    for byte in ciphertext:
        byte &= 0xFF
        i = (i + 1) % 256
        j = (j + s[i]) % 256
        s[i], s[j] = s[j], s[i]
        k = s[(s[i] + s[j]) % 256]
        plaintext.append(byte ^ k)

    return bytes(plaintext)

data = [-21, 13, 97, 41, -65, -101, 5, 34, -13, 50, 40, -105, -29, -122, 77, 45, 90, 42, -93, 85, -86, -43, -76, 108, -117, 81, -79]
key = b'wanyuanshenwande'
len_D = 0x1B
len_k = 0x10

res = rc4_decrypt(data, key)
print(f"res = {res}")

