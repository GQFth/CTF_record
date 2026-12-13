#!/usr/bin/env python3

from Crypto.Util.number import *
from flag import flag

def keygen(nbit, r):
	while True:
		# 得到 p, q
		p, q = [getPrime(nbit) for _ in '__']
		# e, n 得到 比特长为16 的随机素数
		e, n = getPrime(16), p * q
		phi = (p - 1) * (q - 1)
		# 计算最大公约数 e, phi, 判断是否互质.
		if GCD(e, phi) == 1:
			# 截取 n 和 e
			N = bin(n)[2:-r]
			E = bin(e)[2:-r]
			PKEY = N + E
			# 得到 pkey 元组
			pkey = (n, e)
			# 返回 PKEY, pkey
			return PKEY, pkey

def encrypt(msg, pkey, r):
	m = bytes_to_long(msg)
	n, e = pkey
	# 加密脚本
	c = pow(m, e, n)
	C = bin(c)[2:-r]
	return C

r, nbit = 8, 128
# 得到 (n, e) 和 N + E
PKEY, pkey = keygen(nbit, r)
# 2 进制 转成 10 进制 
print(f'PKEY = {int(PKEY, 2)}')
# 得到Flag
FLAG = flag.lstrip(b'CCTF{').rstrip(b'}')
# 加密
enc = encrypt(FLAG, pkey, r)
# 
print(f'enc = {int(enc, 2)}')