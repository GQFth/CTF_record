from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_v1_5
import base64
import gmpy2

# 私钥
key = RSA.importKey(open(r'E:\ctf\crypto\[SWPUCTF 2022 新生赛]Welcome to Modern Cryptography\Private Key.txt', 'rb').read())
# 创建 加密/解密 对象 并绑定密钥 为 私钥
cipher = PKCS1_v1_5.new(key)
# 密文
c_bytes = base64.b64decode(open(r'E:\ctf\crypto\[SWPUCTF 2022 新生赛]Welcome to Modern Cryptography\Message.txt', 'rb').read())
# .decrypt() 解密方法
decrypted = cipher.decrypt(c_bytes, '')
print(decrypted)