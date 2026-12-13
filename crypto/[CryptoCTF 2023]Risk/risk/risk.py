#!/usr/bin/env python3

from Crypto.Util.number import *
from secret import m, flag

def genPrime(m, nbit):
	assert m >= 2
	while True:
		# 生成长度为 getRandomNBitInteger(n) n 的随机数
		a = getRandomNBitInteger(nbit // m)
		r = getRandomNBitInteger(m ** 2 - m + 2)
		p = a ** m + r
		# 不停 的 创建随机数 a, r 
		# 直到 这个 p 是素数, 再返回 (p, r)
		if isPrime(p):
			return (p, r)

def genkey(m, nbit):
	# 获得 两对随机数
	# 使得 p = a ** m + r (a 是得到的随机数)
	# q, s 也是同理
	p, r = genPrime(m, nbit // 2)
	q, s = genPrime(m, nbit // 2)
	n = p * q
	e = r * s
	# 得到 n 和 e 并返回
	return (e, n)

# 加密
def encrypt(msg, pkey):
	e, n = pkey
	m = bytes_to_long(msg)
	c = pow(m, e, n)
	return c

# 得到 e, n
pkey = genkey(m, 2048)
# 得到密文
enc = encrypt(flag, pkey)

print(f'pkey = {pkey}')
print(f'enc = {enc}')