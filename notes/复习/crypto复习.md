题目
```
[[鹤城杯 2021]easy_crypto - CTF 题目 - NSSCTF](https://www.nssctf.cn/problem/453)
```

![[Pasted image 20261021112811.png]]




题目
```
[[强网拟态 2021]拟态签到题 - CTF 题目 - NSSCTF](https://www.nssctf.cn/problem/596)
```

![[Pasted image 20261021113416.png]]




题目
```
[[SWPUCTF 2021 新生赛]crypto8 - CTF 题目 - NSSCTF](https://www.nssctf.cn/problem/420)
```

![[Pasted image 20261021114218.png]]




题目

```
[[SWPUCTF 2021 新生赛]crypto7 - CTF 题目 - NSSCTF](https://www.nssctf.cn/problem/419)
```

![[Pasted image 20261021114417.png]]





题目

```
[[SWPUCTF 2021 新生赛]crypto6 - CTF 题目 - NSSCTF](https://www.nssctf.cn/problem/418)
```

![[Pasted image 20261021115311.png]]




题目

```
[[SWPUCTF 2021 新生赛]ez_caesar - CTF 题目 - NSSCTF](https://www.nssctf.cn/problem/430)
```

![[Pasted image 20261021115521.png]]

```
看加密代码，好像是实现了base64的编码， 尝试解码base64 得到结果
```

![[Pasted image 20261021115603.png]]




题目

```
[[SWPUCTF 2021 新生赛]crypto10 - CTF 题目 - NSSCTF](https://www.nssctf.cn/problem/422)
```

```
注意到这里的字符串类似凯撒移位，而我们可以尝试rot13这个经典的移位加密
如果想双重确定的话，可以写个脚本
```

![[Pasted image 20261021120213.png]]

![[Pasted image 20261021115812.png]]



题目
```
[[LitCTF 2023]Hex？Hex！(初级) - CTF 题目 - NSSCTF](https://www.nssctf.cn/problem/3887)
```

![[Pasted image 20261021123744.png]]



题目

```
[[鹤城杯 2021]A_CRYPTO - CTF 题目 - NSSCTF](https://www.nssctf.cn/problem/450)
```

```
rot13 -> hex -> base32 -> base64
```

![[Pasted image 20261021124148.png]]




题目

```
[[BJDCTF 2020]base?? - CTF 题目 - NSSCTF](https://www.nssctf.cn/problem/691)
```

![[Pasted image 20261021125243.png]]

```
给了我们一个表，和一个密文，我们注意到这个是base64
根据长度好像也不是base64换表
那么就剩下了在原base64码表中重新选择拼接密文

将字典翻转，然后按照密文得到对应的下标索引，然后再从原码表中获得密文
再进行base64解密
```

![[Pasted image 20261021125235.png]]




题目

```
[[SWPUCTF 2021 新生赛]crypto2 - CTF 题目 - NSSCTF](https://www.nssctf.cn/problem/413)
```

![[Pasted image 20261021125722.png]]

```
p 和 q 都是512位的随机素数
m1 是flag的字节编码 转 字符 
要使用共模攻击， 那么写个脚本
a = pow(e1, -1, e2)
b = (1 - a * e1) // e2

得到 flag

NSSCTF{xxxxx******xxxxx}
```

![[Pasted image 20261113153332.png]]

![[Pasted image 20261114094818.png]]



题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=d232438d-9b37-4f75-8838-1b4f158c9b8f)
大帝的密码武器
```

![[Pasted image 20261028184019.png]]

![[Pasted image 20261028184029.png]]

```
既然是大帝的密码, 那大概率就是凯撒移位密码.
通过枚举 26 位, 查看哪个是我们需要的密码, 有两种方法, 直接枚举 密文 ComeChina.
或者 先枚举 提示得到 最后可能的偏移量, 然后再进行移位.
```

![[Pasted image 20261028184349.png]]

![[Pasted image 20261028184402.png]]

```
最后得到
PbzrPuvan
```




题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=31bf6864-5a93-4920-9d63-f2c36cd0e693)
传感器
```

```
较难的一道题, 因为做这种进制转换的不多
```

![[Pasted image 20261028185138.png]]

```
曼联解密, 这里要用到这个人的算法, 将进制反转

这是基础规则
	01011 -> 11
	0110 -> 10
	1010 -> 00
	1001 -> 01

具体的脚本写在了文件夹中.
```

![[Pasted image 20261028185336.png]]






题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=b9d3c406-aabe-4d32-a518-6da4bcd87c06)
篱笆墙的影子
```

![[Pasted image 20261102084938.png]]

```
注意到flag是在奇数索引位值,
那我们直接将奇数位和偶数位提取后拼接, 是不是可以得到flag
```

```python
s = "felhaagv{ewtehtehfilnakgw}"

first = s[::2]    # 奇数位（索引 0,2,4,...）
second = s[1::2]  # 偶数位（索引 1,3,5,...）
  
ans = first + second
print(ans)
```

```
得到flag
```




```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dall&challenge=922c513e-e335-4f3c-b8a8-abc66773bb89)
RSA3
```

```
c1 = m^e1 mod n
c2 = m^e2 mod n

已知
gcd(e1, e2) = 1
m = c1^d1 mod n
m = c2^d2 mod n

c1^s1 mod n = m^(e1*s1) mod n
c2^s2 mod n = m^(e2*s2) mod n

c1^s1*c2^s2 mod n = m^(e1*s1+e2*s2) mod n 
c1^s1*c2^s2 = m mod n

m = (c1^s1 * c2^s2) % n

解码得到flag
flag{49d91077a1abcb14f1a9d546c80be9ef}
```

![[Pasted image 20261114095603.png]]


题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dall&challenge=cf510e4e-3159-4296-97ad-dd483322c36b)
传统知识+古典密码
```

![[Pasted image 20261104221440.png]]

![[Pasted image 20261105082525.png]]

```
找到密码表, 然后将其转码, 但是注意到最后还有一个 "+甲子", 一甲子是60年, 每个加60, 得到了密文
XZSDMFLZ

手写脚本根本出不来, 或者说不用函数根本出不来.
所以我们使用 在线网站 先进行栅栏解密, 再用凯撒移位得到 flag.
SHUANGYU 还要大写
```

![[Pasted image 20261105084604.png]]




题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dall&challenge=22420fad-675d-48a7-adb7-2ab894c932bf)
RSA2
```

![[Pasted image 20261105090704.png]]

```
我们已知 n = p * q
e * d ≡ 1 (mod phi)
phi = (p - 1) * (q - 1)

题目中给了 dp, 
dp = d (mod p - 1)
此时的dp 是 d / (p - 1) 的余数.
被除数 / 除数 = 商 + 余数
d / (p - 1) = k ...... dp
此时我们不知道 商, 所以设为 k.
d = k * (p - 1) + dp
得到该式子


我们还需要将 d = k * (p - 1) + dp, 代入到 条件2(e * d ≡ 1 (mod phi))中:
原式 = e * (k * (p - 1) + dp) ≡ 1 (mod phi)
	 = e * (k * (p - 1) + dp) ≡ 1 (mod (p - 1) * (q - 1))
	 (这里注意到, 左右都有 p - 1, 我们举个例子)

例子:
3 * 5 + 7
假设 (mod 5), 得到 3 * 5 + 7 (mod 5) = 22 mod 5 = 2

证明 3 * 17 ≡ 1 (mod 5)
3 * 17 = 51, 51 mod 5 = 1
1 mod 5 = 1,
所以 3 * 17 ≡ 1 (mod 5)

那我们能不能写成 3 * 17 (mod 5) = 1 呢? 
51 mod 5 = 1, 所以也成立.

再回到原式:
	 = e * k * (p - 1) + e * dp ≡ 1 (mod (p - 1) * (q - 1))
	 = e * dp ≡ 1 mod (q - 1)

此时的 e * dp - 1 必须是 (p - 1) 的整数倍, 才能被消掉.
所以设k, 
e * dp - 1 = k * (p - 1)
e * dp - 1 = k * p - k
k * p = e * dp - 1 + k
p = (e * dp - 1 + k) / k

得到式子
p = (e * dp - 1) / k + 1

那得到了 p, 就得到了 q = n / p.

所以脚本如下:
```

![[Pasted image 20261105094301.png]]

```
得到 flag
```




题目

```
[[SWPUCTF 2021 新生赛]ez_rsa - CTF 题目 - NSSCTF](https://www.nssctf.cn/problem/431)

p = 1325465431
q = 152317153
e = 65537
计算出d,将d用MD5加密后包裹NSSCTF{}提交

md5 可以用 hashlib 库, hashlib.md5(str(b).encode).hexdigest()

很简单的一道题
```

![[Pasted image 20261113140757.png]]




```
[[SWPUCTF 2021 新生赛]pigpig - CTF 题目 - NSSCTF](https://www.nssctf.cn/problem/432)


得到一个图片, 其中有密文, 是猪圈加密

[CTF在线工具-在线猪圈密码加密|在线猪圈密码解密|猪圈密码算法|Pigpen Cipher](http://www.hiencode.com/pigpen.html)

得到明文
whenthepigwanttoeat
NSSCTF{whenthepigwanttoeat}
```

![[bajie.jpg]]




题目

```
[[SWPUCTF 2021 新生赛]traditional - CTF 题目 - NSSCTF](https://www.nssctf.cn/problem/433)

按照图进行转换即可.
```

![[Pasted image 20261113141951.png|545]]



```
[[羊城杯 2021]Bigrsa - CTF 题目 - NSSCTF](https://www.nssctf.cn/problem/227)

得到了 两个 n, 并且这两个 m 是嵌套在一起加密的, 我们先解密m2, 再用 m2 解 m1.

写个脚本. 得到flag

SangFor{qSccmm1WrgvIg2Uq_cZhmqNfEGTz2GV8}
```

![[Pasted image 20261113163846.png]]




题目

```
[[LitCTF 2023]家人们！谁懂啊，RSA签到都不会 (初级) - CTF 题目 - NSSCTF](https://www.nssctf.cn/problem/3891)

签到题
LitCTF{it_is_easy_to_solve_question_when_you_know_p_and_q}
```

![[Pasted image 20261113181810.png]]




题目

```
[[LitCTF 2023]Is this only base? - CTF 题目 - NSSCTF](https://www.nssctf.cn/problem/3968)

SWZxWl=F=DQef0hlEiSUIVh9ESCcMFS9NF2NXFzM
栅栏解密 Fail Fence

SWZxWlFDe0liUV9ScF9FNFMzX2NSMCEhISEhfQ==
from base64

IfqZQC{IbQ_Rp_E4S3_cR0!!!!!}
rot 13 数量 29

LitCTF{LeT_Us_H4V3_fU0!!!!!}


得到密文, 发现其中包含 =, 我们使用 栅栏将其= 移至 最后, 然后使用 from base64 得到 近似密文的值,
最后使用 rot13 修改偏移量, 得到 flag

```

![[Pasted image 20261113191805.png]]



```
[[SWPU 2020]happy - CTF 题目 - NSSCTF](https://www.nssctf.cn/problem/149)
c 和e, 以及两个方程, 我们需要解方程, 然后将得到的 p 和 q, 解决 c
那么脚本为:
得到flag

b'flag{happy_rsa_1}'
```

![[Pasted image 20261113194505.png]]


题目

```
[[SWPUCTF 2021 新生赛]crypto4 - CTF 题目 - NSSCTF](https://www.nssctf.cn/problem/416)

只给了 e, c, n, 没有给 p, q, 需要分解 n
```

![[Pasted image 20261114101140.png]]

![[Pasted image 20261114101229.png]]



题目

```
[[SWPUCTF 2021 新生赛]crypto9 - CTF 题目 - NSSCTF](https://www.nssctf.cn/problem/421)

签到题
```



题目

```
[[安洵杯 2019]JustBase - CTF 题目 - NSSCTF](https://www.nssctf.cn/problem/723)

得到一串乱码, 查看题解得知是特殊字符对应的键盘上的数字, 我们只需要将 
!: 1, 这样依次写出得到的字典对进行转换既可以得到编码

发现得到的编码是 base64 解码得到 flag

CTF{22-QWERTYUIO-PLKJHGFDS-AZXCVBNM}
```

![[Pasted image 20261114102357.png]]



题目

```
[[NSSCTF 2022 Spring Recruit]classic - CTF 题目 - NSSCTF](https://www.nssctf.cn/problem/2077)

给了一串 flag, 我们需要凯撒移位, 我用 rot13, 得到flag
NSSCTF{NBQXMZK7MFPW42LDMVPXI4TZ_fakeflagtrybase}
```

![[Pasted image 20261114102739.png]]




题目

```
[[鹤城杯 2021]Crazy_Rsa_Tech - CTF 题目 - NSSCTF](https://www.nssctf.cn/problem/452)

给了我们两个数字, n, c, e, 其中 e 很小,
说明是 低加密广播, 我们写个脚本攻击.

```

![[Pasted image 20261114113239.png]]



题目

```
[[AFCTF 2018]BASE - CTF 题目 - NSSCTF](https://www.nssctf.cn/problem/932)

发现 base16 可以解码, 并且尝试解码后始终没有得到flag, 猜测可能是 base 爆破, 写个脚本.

得到 flag
afctf{U_5h0u1d_Us3_T00l5}
```

![[Pasted image 20261114121645.png]]




题目

```
[[SWPUCTF 2021 新生赛]crypto5 - CTF 题目 - NSSCTF](https://www.nssctf.cn/problem/417)

我们已知 flag, n. 没有 e, 说明是 e 小指数攻击.

一般来说小指数攻击的 e 都在 1~3 .

尝试爆破, 确认了 e = 3.
所以 已知 e, c, n, 我们就开始爆破
a, check_ = iroot(c + i * n, e)
如果 check == 1, 就在代表, c + i * n 能开 e 次 
得到 a, 解码得到 flag

b'NSSCTF{because_i_like}'
```

![[Pasted image 20261114141133.png]]




题目

```
[[AFCTF 2018]Vigenère - CTF 题目 - NSSCTF](https://www.nssctf.cn/problem/945)

用在线工具得到flag
```

 

题目

```
[[BJDCTF 2020]rsa - CTF 题目 - NSSCTF](https://www.nssctf.cn/problem/688)

要仔细阅读代码, 会有漏洞, n1 和 n2 用的是同一个 q, 我们直接求公约数就可以得到q

```


![[Pasted image 20261114162630.png]]



题目

```
[[BJDCTF 2020]EasyRSA - CTF 题目 - NSSCTF](https://www.nssctf.cn/problem/689)

需要推导公式, 和认识函数
写个脚本, 得到flag
BJD{Advanced_mathematics_is_too_hard!!!}
```

![[Pasted image 20261114164811.png]]



题目

```
[[HDCTF 2023]Normal_Rsa - CTF 题目 - NSSCTF](https://www.nssctf.cn/problem/3769)

签到题,
```

![[Pasted image 20261114170955.png]]




题目

```
[[CISCN 2023 初赛]Sign_in_passwd - CTF 题目 - NSSCTF](https://www.nssctf.cn/problem/4050)
得到文件, 发现是一串密文, 和一个 带%的字符串,

先进行 url 解码, 得到了自定义的base64字典, 再使用 from base64解码

得到flag
```

![[Pasted image 20261114171453.png]]

![[Pasted image 20261114171547.png]]



题目

```
[[BJDCTF 2020]rsa_output - CTF 题目 - NSSCTF](https://www.nssctf.cn/problem/690)

共模攻击
有gmpy2的话:
g, a, b = gmpy2.gcdext(e1, e2)
m = (pow(c1, a, n) * pow(c2, b, n)) % n

手写的话:
a = pow(e1, -1, e2)
b = (1 - a * e1) // e2
m = (pow(c1, a, n) * pow(c2, b, n)) % n
得到flag

```


![[Pasted image 20261114172839.png]]



题目

```
[[SWPUCTF 2021 新生赛]crypto1 - CTF 题目 - NSSCTF](https://www.nssctf.cn/problem/412)

这把你注意, 给了我们 flag1, flag2, n, 还有 e1 * e2
我们需要分解 e1*e2, 那么我们将
写个脚本, 注意, 如果我们直接求 质数对, 我们是得不到 flag, 我们需要爆破所有组合.
但是如果 e1, e2 不互质时, 我们需要将 对 m 开 g 次.
m = gmpy2.iroot(m, g)

当然在 e1, e2 互质时, 我们求 
a = pow(e1, -1, e2)
b = (1 - a * e1) // e2

但是如果不互质, 我们就需要, 
g = math.gcd(e1, d2)
a = pow(e1 // g, -1, e2 // g)
b = (g - a * e1) // e2

其中我们需手写 iroot,
def iroot(m, k):
	l, r = 1, 1 << ((m.bit_length() + k - 1) // k)
	while l <= r:
		mid = (l + r) // 2
		p = mid ** k
		if p == n: return mid, True
		elif p < n: l = mid + 1
		else: r = mid - 1
	return r, False

g = 7
b'NSSCTF{d64dba66-b608-4255-b888-0b0f25c2f90e}'
```

![[Pasted image 20261114185302.png]]

![[Pasted image 20261114191352.png]]

![[Pasted image 20261114192123.png]]




题目

```
[[NSSCTF 2022 Spring Recruit]Vigenere - CTF 题目 - NSSCTF](https://www.nssctf.cn/problem/2079)

在线网站直接解
```

![[Pasted image 20261114193402.png]]



题目

```
[[UTCTF 2020]basics - CTF 题目 - NSSCTF](https://www.nssctf.cn/problem/201)

得到二进制编码
from binary

得到一些提示和base64编码
from base64

得到了一些对话, 需要凯撒移位 10, rot17 偏移 16 也可以.
得到编码

然后用单表替换 quipqiup 得到flag, vtsoid=unflag
解码得到flag

unflag{j0h_np4nd_hp4n_m_y4ll_ystwn0}
```

![[Pasted image 20261114193842.png]]

![[Pasted image 20261114193858.png]]

![[Pasted image 20261114194534.png]]

![[Pasted image 20261114194545.png]]

![[Pasted image 20261114194741.png]]




题目

```
[[LitCTF 2023]md5的破解 - CTF 题目 - NSSCTF](https://www.nssctf.cn/problem/3971)

发现给了我们一段md5密文, 和一个不完全的明文, 我们需要爆破.

写个脚本, 爆破这几位的 字符, 都给了提示 只有 小写字母和数字.
LitCTF{md5can123dexrypt213thoughcrpsh}
```

![[Pasted image 20261115135327.png]]

![[Pasted image 20261115140317.png]]





```
[[GWCTF 2019]babyRSA - CTF 题目 - NSSCTF](https://www.nssctf.cn/problem/247)

给了我们加密逻辑 和 m1, m2,
需要我们接出来 c1, c2, 然后再去解方程,
其中的 N 是两个 相近的 p, q 因为脚本中写到了, 
q 是 p 的下一个 素数,
所以我们在这里可以使用 费马小定理去爆破, 也可也使用 开平方然后再去 nextprime 下一个素数.
但是第二种方法需要 sympy 库, 所以是备选.

解方程有两种方法, 调库, 或者 反推公式, 当然第二种最难.
sage, 或者推公式.

已知
c1 = f1 + f2, c2 = f1^3 + f2^3
这里需要直接开 3 次
f1^3 + f2^3 = (f1 + f2) * (f1^2 - f1*f2 + f2^2) = c1 * (c1^2 - 3 *f1*f2)
这个是基础等价公式
f1^3 + f2^3 = (f1 + f2) * ((f1 + f2)^2 - 3*f1*f2)
得到
f1*f2 = ((c1^2 - c2) / c1) / 3

最后得到
K = c1^2 - 4 * (c1^2 - c2/c1) / 3 = (4*c2/c1 - c1^2)/3
f1, f2 = (c1±isqrt(K))/2

GWHT{f709e0e2cfe7e530ca8972959a1033b2}

我更倾向于调库
```

![[Pasted image 20261115143629.png]]

![[Pasted image 20261115143704.png]]

![[Pasted image 20261115144403.png]]

![[Pasted image 20261115144801.png]]

![[Pasted image 20261115145656.png]]





题目

```
[[安徽省赛 2021]别忘了往下看 - CTF 题目 - NSSCTF](https://www.nssctf.cn/problem/595)

给了一串base64密文, 解码得到了键盘加密, 解码得到了.

sryhwruogdkyu
flag{sryhwruogdkyu}

```



![[Pasted image 20261115145827.png]]



题目

```
[[CISCN 2022 西南]rsa - CTF 题目 - NSSCTF](https://www.nssctf.cn/problem/2394)

gmpy2.lcm(a, b) 求最小公倍数, 那么我们是不是可以爆破得到 他们的值.

这个题有点运行成分, 我看到这个 lcm 最小公倍数尝试 用最小公倍数爆破, 发现而 2 * lcm 就是我们想要的值, 所以秒出答案

问了一下ai知道了, 还有一种方法, lcm 就相当于是 (p - 1) * (q - 1),
d = pow(e, -1, lcm)
m = pow(c, d, n)
解码就行

b'h3ll0_wo21d!'

第二种方法更好.
```


![[Pasted image 20261115150304.png]]

![[Pasted image 20261115151015.png]]

![[Pasted image 20261115161216.png]]




题目

```
[[闽盾杯 2021]decode - CTF 题目 - NSSCTF](https://www.nssctf.cn/problem/944)

给了我们 3 对 n, e, c, 
好像不是共模攻击, 我们是不是要分解 n, 不是根据题解思路, 我么需要分解公因数.
也就是 公因子攻击.

我们需要先分解p, q, 分别从 (1, 2) 和 (2, 3) 中分解, 然后得到了 flag
注意第三组时我们需要 q, n3 // q
结束

flag{G00d_w4y_tO_cR4ck_RS4}
```


![[Pasted image 20261115161447.png]]

![[Pasted image 20261115163404.png]]

![[Pasted image 20261115163356.png]]





题目

```
[[HGAME 2022 week3]RSA attack 3 - CTF 题目 - NSSCTF](https://www.nssctf.cn/problem/1868)

我们已知 n, e, c, 感觉 n 分解不了, 没有其他信息, 除了暴力分解n 我没有其他思路.

查看题解得知, 这是 需要纳维攻击, 当 e 非常大 或者 d 非常小时,
我们就可以使用 纳维攻击.
```

![[Pasted image 20261115190939.png]]



题目

```
[[黑盾杯 2020]Round - CTF 题目 - NSSCTF](https://www.nssctf.cn/problem/859)

:D@J::K=r<ecXi^\[V:X\jXit
rot 47, key = 9
CMISCCTF{Enlarged_Caesar}
```





题目

```
[[HUBUCTF 2022 新生赛]RSAaaa - CTF 题目 - NSSCTF](https://www.nssctf.cn/problem/2587)

打开发现有一堆密文和 n, e, 那我们逐个解码得到了

发这个密文里面有 {}, 自己查看编码格式好像还有 NSSCTF{ 但是断断续续, 我们先确定位置, 然后逐个提取出来

78N,83S,83S,67C,84T,70F,123{,480,568,480,480,
78 N 83 S 83 S 67 C 84 T 70F123{480568...

也就是 第 3 个就是我们想要的 字符, 

写个脚本, 发现是之前多写了一个 +=, 删掉得到flag

```

![[Pasted image 20261118153329.png]]

![[Pasted image 20261118153341.png]]

![[Pasted image 20261118153734.png]]




```
[[AFCTF 2018]Morse - CTF 题目 - NSSCTF](https://www.nssctf.cn/problem/931)

-..../.----/-..../-..../-..../...--/--.../....-/-..../-..../--.../-.../...--/.----/--.../...--/..---/--.../--.../....-/...../..-./--.../...--/...--/-----/...../..-./...--/...--/...--/....-/...--/...../--.../----./--.../-..
from morse 

61666374667B317327745F73305F333435797D
from hex 

afctf{1s't_s0_345y}
```




```
[[CISCN 2021初赛]rsa - CTF 题目 - NSSCTF](https://www.nssctf.cn/problem/838)

最后给了我们 p3>>200, 丢失低位200位, 我们要使用高位攻击, 这里需要用到 sage

这里我不会, 太难了
```

```python
sage: kbits = 200
....: pbar = p3_lose200 << kbits
....: PR.<x> = PolynomialRing(Zmod(N3))
....: f = pbar + x
....:
....: # 注意这里是 beta = 0.5（不是 bata）
....: roots = f.small_roots(X = 2^kbits, beta = 0.5)
....: print("找到的根:", roots)
....:
....: if roots:
....:     x0 = Integer(roots[0])
....:     p3 = pbar + x0
....:     q3 = N3 // p3
....:     assert p3 * q3 == N3, "分解失败"
....:     print("OK, p3 =", p3)
....:     phi3 = (p3 - 1) * (q3 - 1)
....:     d3 = inverse_mod(e3, phi3)
....:     msg3 = Integer(power_mod(s4, d3, N3))
....:     print("msg3:", msg3.to_bytes((msg3.bit_length() + 7) // 8, 'big'))

sage: for i in range(100000):
....:     m1, exact = (s1 + i * N1).nth_root(3, truncate_mode=True)
....:     if exact:
....:         msg1 = int(m1).to_bytes((int(m1).bit_length() + 7) // 8, 'big')
....:         print("msg1:", msg1)
....:         break

sage: g, a, b = xgcd(17, 65537)
....: m2 = (power_mod(s2, a, N2) * power_mod(s3, b, N2)) % N2
....: msg2 = int(m2).to_bytes((int(m2).bit_length() + 7) // 8, 'big')
....: print("msg2:", msg2)

sage: import hashlib
....: msg3_bytes = int(msg3).to_bytes((int(msg3).bit_length() + 7) // 8, 'big')
....: text = msg1 + msg2 + msg3_bytes
....: print("完整明文:\n", text.decode())
....: print("最终 Flag:", f"flag{{{hashlib.md5(text).hexdigest()}}}")
```



```
[ctf.show](https://ctf.show/challenges#%E8%90%8C%E6%96%B0_%E5%AF%86%E7%A0%811-74)
## 萌新_密码1

53316C6B5A6A42684D3256695A44566A4E47526A4D5459774C5556375A6D49324D32566C4D4449354F4749345A6A526B4F48303D

from hex -> from base64 -> from caser key = 19
KEY{dffb06a33eeeb0d259c84bd8cf146d08-}
```

![[Pasted image 20261118162831.png]]



```
[ctf.show](https://ctf.show/challenges#%E8%90%8C%E6%96%B0_%E5%AF%86%E7%A0%812-75)
## 萌新_密码2

rdcvbg 2qase3 6tghu7
键盘加密 
fwy

KEY{fwy}
```



```
[ctf.show](https://ctf.show/challenges#%E8%90%8C%E6%96%B0%20%E5%AF%86%E7%A0%813-78)
## 萌新 密码3

-- --- .-. ... . ..--.- .. ... ..--.- -.-. --- --- .-.. ..--.- -... ..- - ..--.- -... .- -.-. --- -. ..--.- .. ... ..--.- -.-. --- --- .-.. . .-. ..--.- -- -- -.. -.. -- -.. -- -.. -- -- -- -.. -.. -.. /-- -.. -- -.. -.. --/ -- -- -- -- -- /-- -.. -.. -- -.. -- /-- -.. -.. --

MORSE_IS_COOL_BUT_BACON_IS_COOLER_MMDDMDMDMMMDDDDMDDMMMMMDDMDMDDM

flag{MORSE_IS_COOL_BUT_BACON_IS_COOLER_MMDDMDMDMMMDDDDMDDMMMMMDDMDMDDM}

但是不行, 注意到提示想吃培根, 是不是培根加密bacon

需要把 M 换成 a, D 换成 b
MMDDMDMDMMMDDDDMDDMMMMMDDMDMDDM

aabbababaaabbbbabbaaaaabbababba

GWQNDM

flag{MORSE_IS_COOL_BUT_BACON_IS_COOLER_GWQNDM}

他这个密文好像写的有问题, 我们重新走一遍得到了
flag{MORSE_IS_COOL_BUT_BACON_IS_COOLER_GUOWANG}
flag{GUOWANG}
```

![[Pasted image 20261118165453.png]]

![[Pasted image 20261118165703.png]]



```
[ctf.show](https://ctf.show/challenges#%E8%90%8C%E6%96%B0%20%E9%9A%90%E5%86%994-83)
## 萌新 隐写4

在word文件的编码中找到了
{F1E327BC-269C-435d-A152-05C5408002CA}
但是不是, 查看题解得知, 需要在 word 设置里面 -> 显示 -> 隐藏文字 
把这个勾选

得到flag

flag{word_stega}
```

![[Pasted image 20261118171756.png]]

![[Pasted image 20261118171934.png]]




```
[ctf.show](https://ctf.show/challenges#%E8%90%8C%E6%96%B0%20%E5%AF%86%E7%A0%81#4-84)

## 萌新 密码#4

只尝试了 base64 -> base85, 但是得到了 编码不全的明文.

查看题解得知, 我们需要 
Ao(mgHX^E)ARAnTF(J]f@&lt;6". 没有进行 html 解码

因为这里包含 '&It;' -> '<'
进行了 html 解码
Ao(mgHX^E)ARAnTF(J]f@<6". 

再 base85 得到 flag

flag{base_base_base}
```

![[Pasted image 20261118173005.png]]




```

```














