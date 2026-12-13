from sage.all import *
from random import randint , shuffle
import hashlib
from Crypto.Util.number import *
from Crypto.Cipher import AES
from flag import flag

p = 2**1105 - 1335
k = 99
n = 24
alpha = 2
# p 大素数, k 矩阵数量, n 矩阵大小, alpha 随机矩阵元素范围

GFp = GF(p)
# 创建有限域 域的大小是 p

def pad(m):
    return m + (16 - (len(m) % 16)) * bytes([16 - (len(m) % 16)])
# ai: 这是 pkcs填充函数
# aes块大小是 16 字节, pad_len = 16 - (len(m) % 16) 计算需要填充多少字节
# bytes([pad_len]) 单独创建一个单字节 bytes 对象, 值为 pad_len * bytes([pad_len])

def genmatrix(x , y):
    M = random_matrix(ZZ , n , n , x = x , y = y+1)
    # 生成一个 n * n 的整数矩阵
    # ZZ 整数环
    # x = x 矩阵元素的最小值 (包含)
    # y = y + 1 整数元素的最大值 (不包含 所以 y + 1)
    # 元素范围为 x, x + 1, ..., y  {0, 1, 2}
    
    M = Matrix(GFp , M)
    # 转换为有限域上的矩阵

    while M.rank() != n:
    # 检查满秩, M.rank() 返回矩阵的秩, 知道 M.rank() == n 结束
        M = random_matrix(ZZ , n , n , x = x , y = y+1)
        M = Matrix(GFp , M)
    return M

def keygen():
    # 创建一个数组
    Alist = []
    # 我们枚举 k,
    for i in range(k):
        A = genmatrix(0 , alpha)
        Alist.append(A)
    D = genmatrix(0 , alpha)

    E = random_matrix(GFp , n , n)
    while E.rank() != n:
        E = random_matrix(GFp , n , n)

    E_1 = E**(-1)
    _Alist = []
    for i in range(k):
        _A = E * Alist[i]*D *E_1
        _Alist.append(_A)
    return _Alist , (E , D , Alist)

def enc(pk , m):
    rangelist = list(range(k))
    shuffle(rangelist)
    c = pk[rangelist[0]]
    for i in range(k-1):
        c *= pk[rangelist[i+1]]

    key = hashlib.sha256(str(rangelist).encode()).digest()
    aes = AES.new(key = key , mode = AES.MODE_ECB)
    flagc = aes.encrypt(pad(m))
    return c , flagc

pk , sk = keygen()
save(pk ,"pk.sobj")
c , flagc = enc(pk , flag)

save(c , "c.sobj")
print(flagc)
#b'lD\xfc\xf4\xdb+\xcd\xbd\xff\x1a!C\x0e\x16\t\xa7:<\x94<\xac(M(i\xee\xf9B\xc7\xea}\x1b\x86\xf8e\xff\xa8<\xc2\xf0\x02P\xd8%$\xc3\xe9-'