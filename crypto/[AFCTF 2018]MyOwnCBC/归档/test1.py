from Crypto.Cipher import AES
from Crypto.Util.number import *

with open(r'E:\ctf\crypto\[AFCTF 2018]MyOwnCBC\归档\flag_cipher', 'rb') as f:
    c = f.read()

nums = [c[i : i + 32] for i in range(0, len(c), 32)]
for i in range(len(nums) - 1, 0, -1):
    aes = AES.new(nums[i - 1], AES.MODE_ECB)
    nums[i] = aes.decrypt(nums[i])

print(b''.join(nums))