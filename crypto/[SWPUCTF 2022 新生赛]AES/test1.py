from Crypto.Cipher import AES
import base64

def aes_solve(key, iv, enc):
    # 解码
    enc = base64.b64decode(enc)

    # AES-CBC 解密
    cipher = AES.new(key.encode(), AES.MODE_CBC, iv.encode())
    dec = cipher.decrypt(enc)

    # 去掉填充
    dec = dec.rstrip()

    return dec.decode()

iv = '1229002635654321'
key = 'nssctfneedcrypto'
enc = '862EoKZMO3sqpNlzyvIW5G/8MFeAI/zgGXcgi5eNOL8='

dec = aes_solve(key, iv, enc)
print(dec)