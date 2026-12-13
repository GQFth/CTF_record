print 'Try to solve the 3 ECC'

from secret import flag
from Crypto.Util.number import *
assert(flag[:5]=='flag{')
flag = flag[5:-1]
num1 = bytes_to_long(flag[:7])
num2 = bytes_to_long(flag[7:14])
num3 = bytes_to_long(flag[14:])



def ECC1(num):
	p = 146808027458411567
	A = 46056180
	B = 2316783294673
	E = EllipticCurve(GF(p),[A,B])
	# 椭圆曲线定义 GF(p): 模p的整数域 {0, 1, 2, ..., p - 1}
	# [A, B] : y^2 = x^3 + A·x + B

	P = E.random_point() 
	# 随机取一点

	Q = num*P
	print E
	print 'P:',P
	print 'Q:',Q

def ECC2(num):
	p = 1256438680873352167711863680253958927079458741172412327087203
	#import random
	#A = random.randrange(389718923781273978681723687163812)
	#B = random.randrange(816378675675716537126387613131232121431231)
	A = 377999945830334462584412960368612
	B = 604811648267717218711247799143415167229480
	E = EllipticCurve(GF(p),[A,B])
	# 椭圆曲线定义 GF(p): 模p的整数域 {0, 1, 2, ..., p - 1}
	# [A, B] : y^2 = x^3 + A·x + B

	P = E.random_point() 
	# 随机取一点

	Q = num*P
	print E
	print 'P:',P
	print 'Q:',Q

	factors, exponents = zip(*factor(E.order()))
	# E.order() 返回椭圆曲线上的点的总数（整数）
	# factor(E.order()) 因式分解
	# 例如 n = 2^3 * 3^2 返回 2^3 * 3^2, 数据格式 [(2, 3), (3, 2)]
	# zip(*factor(...)) 
	# 例如 factor(E.order()) 返回 [(p1, e1), (p2, e2)] 其中 p_i 是素数因子, e_i 是对应指数
	# zip(*[(p1, e1), (p2, e2)]) -> [(p1, p2), (e1, e2)] 也就是转置

	primes = [factors[i] ^ exponents[i] for i in range(len(factors))][:-1]
	# 注意这里是幂运算 而不是 异或
	print primes
	dlogs = []
	for fac in primes:
		t = int(int(P.order()) / int(fac))
		# P.order() 点 P 的 阶 （P 在曲线上相加多少次后 回到无穷远点 O）
		# fac 一个素数幂因子
		# t 一个放大因子

		dlog = discrete_log(t*Q,t*P,operation="+")
		# t*P 把 P 放大 t 倍, 这个新点正好是 fac(因为原本 P 的阶 / t = fac)
		# t*Q 把 Q 放大 t 倍, t*Q = t*(num*P) = num*(t*P)
		# discrete_log(A, B) 求解 A = dlog * B 的 dlog

		dlogs += [dlog]
		# 收集所有小模数下的余数

		print("factor: "+str(fac)+", Discrete Log: "+str(dlog)) #calculates discrete logarithm for each prime order
	print num
	print crt(dlogs,primes)
	# 中国剩余定理 dlogs: num 除以每一个小素数幂的余数列表
	# primes 那些小素数幂模数列表
	



def ECC3(num):
	p = 0xd3ceec4c84af8fa5f3e9af91e00cabacaaaecec3da619400e29a25abececfdc9bd678e2708a58acb1bd15370acc39c596807dab6229dca11fd3a217510258d1b
	A = 0x95fc77eb3119991a0022168c83eee7178e6c3eeaf75e0fdf1853b8ef4cb97a9058c271ee193b8b27938a07052f918c35eccb027b0b168b4e2566b247b91dc07
	B = 0x926b0e42376d112ca971569a8d3b3eda12172dfb4929aea13da7f10fb81f3b96bf1e28b4a396a1fcf38d80b463582e45d06a548e0dc0d567fc668bd119c346b2
	E = EllipticCurve(GF(p),[A,B])
	# 定义一个椭圆曲线 GF(p) 表示有限域 莫素数 p 的 整数域
	# 所有运算都在模 p 下进行: 加法、 乘法、 求逆等等
	# [A, B] 表示方程 y^2 = x^3 + A·x + B
	# A 和 B 是曲线系数

	P = E.random_point() 
	# 在椭圆曲线E 上随机取一个点
	Q = num*P

	print E
	print 'P:',P
	print 'Q:',Q

ECC1(num1)
print '=============='
ECC2(num2)
print '=============='
ECC3(num3)

