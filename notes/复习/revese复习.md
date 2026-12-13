题目

```
[[SWPUCTF 2021 新生赛]re1 - CTF 题目 - NSSCTF](https://www.nssctf.cn/problem/444)
```

![[Pasted image 20261022202526.png]]

```
对原加密方式进行逆向解码即可
```

![[Pasted image 20261022202554.png]]

![[Pasted image 20261116124602.png]]

题目

```
[[SWPUCTF 2021 新生赛]简简单单的逻辑 - CTF 题目 - NSSCTF](https://www.nssctf.cn/problem/403)
```

![[Pasted image 20261022202704.png]]

```
逆向解密
这里我们要注意的是 数据被转换为了 16进制， 我们需要取两位的 数字
然后再进行解码异或
```

![[Pasted image 20261022204023.png]]



题目

```
[[NSSCTF 2022 Spring Recruit]easy C - CTF 题目 - NSSCTF](https://www.nssctf.cn/problem/2145)
```


![[Pasted image 20261022204514.png]]

![[Pasted image 20261022204502.png]]


```
[[SWPUCTF 2021 新生赛]re2 - CTF 题目 - NSSCTF](https://www.nssctf.cn/problem/445)
```

```
得到源码后简单进行分析
```

![[Pasted image 20261023081722.png]]

```
写个脚本
```

![[Pasted image 20261023081752.png]]





题目

```
[[SWPUCTF 2022 新生赛]base64 - CTF 题目 - NSSCTF](https://www.nssctf.cn/problem/2654)
```

![[Pasted image 20261023081952.png]]

```
注意到没有换码表，所以常规解密即可
```

![[Pasted image 20261023082140.png]]



题目

```
[[SWPUCTF 2021 新生赛]简简单单的解密 - CTF 题目 - NSSCTF](https://www.nssctf.cn/problem/404)
```

![[Pasted image 20261023084646.png]]

```
逻辑太多，查看题解发现是对称加密rc4，那么只要再加密一次就行
```

![[Pasted image 20261023084809.png]]




题目

```
[[WUSTCTF 2020]level2 - CTF 题目 - NSSCTF](https://www.nssctf.cn/problem/1997)
```

![[Pasted image 20261023085013.png]]







题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=979a401a-225d-4c43-839e-c2a21ae3fc08)
[HDCTF2019]Maze
```

```
有壳, 脱壳后没有发现main
发现有 jmp 无意义跳跃, 为花指令.
将其字节头部改为 90 为 nop 空指令, 即可得到原代码.
```

![[Pasted image 20261101212902.png]]

![[Pasted image 20261101212744.png]]

```
找到了迷宫, 还原一下:

*******+**
******* **
****    **
**   *****
** **F****
**    ****
**********

从 + 走到 F , ssaaasaassdddw
得到flag
```



题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=61cedb7b-8934-4d2f-8466-d2671dc4a5db)
[ACTF新生赛2020]usualCrypt
```

![[Pasted image 20261104152711.png]]

```
得到文件检查main, 
我们先看第一个函数, sub_403CF8 这个好像是将初始化内存.
```

![[Pasted image 20261104152918.png]]

![[Pasted image 20261104153101.png]]

```
回去再看下面的函数.
sub_401080, 这个好像是将字符串进行加密, 推断点是从地址中发现有base64加密的密文. 以及常规的base64字典.
但是这个密文zMXHz3TIgnxLxJhFAdtZn2fFk3lYCrtPC2l9, 看起来像是将base64码表更换后加密的base64密文.
所以我们继续查看这个函数中的函数.
sub_401000
```

![[Pasted image 20261104153230.png]]

![[Pasted image 20261104153704.png]]

![[Pasted image 20261104153718.png]]

```
这个函数是初始化的时候引用的, 那么有很大的可能是将base64码表进行更换的.
双击aBcdefghijklmno, 发现他的值就是这个字符串的, 所以我们得到了他自己的码表的得到方式, 那我们对其进行编写脚本, 得到他的码表即可.
```

![[Pasted image 20261104154426.png]]

![[Pasted image 20261104154539.png]]

![[Pasted image 20261104154607.png]]

```
写完发现这个还是不能解码, 我们注意到, 最后的加密脚本中有一函数sub_401030,
那么我们根据这个脚本对密文进行解码, 应该就可以得到原来的密文, 然后再进行解码就行.
```

![[Pasted image 20261104163206.png]]

![[Pasted image 20261104163453.png]]

```
但是脚本不对, 查看题解得知, 在创建字典时的偏移量是 10, 为什么 ida 反编译是 9 却要写成 10 ?
是因为在地址中, 发现这个 abcdef 指向的是 'B', 本应该是 'A', 所以我们需要 + 1
```

![[Pasted image 20261104163524.png]]

```
得到flag
```




题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dall&challenge=b97e3dfb-b76a-4b1d-89d2-2ecd06b6181f)
[MRCTF2020]hello_world_go
```

![[Pasted image 20261107131847.png]]

![[Pasted image 20261107131948.png]]

```
太多文件, 逐个查找太费劲, 只找关键字
得到 flag

.rodata:00000000004D3C58	00000018	C	flag{hello_world_gogogo}
```



题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dall&challenge=e6a824a4-c63e-45bd-99e1-9cac6f4bcffb)
[FlareOn4]IgniteMe
```

```
得到文件后 检查发现无壳, 
```

![[Pasted image 20261107135827.png]]

```
4010F0函数过滤输入的字符

这里要和 v4 进行异或, 我们但是我们不知道v4 得知, 所以打断点动态调试.

得到 v4 的值为 4
```

![[Pasted image 20261107135917.png]]

![[Pasted image 20261107140046.png]]

![[Pasted image 20261107140457.png]]

![[Pasted image 20261107140308.png]]

```
但是我们不知道byte_403000数组的值, 我们打开16进制视图, 知道了他和其他数组在一起的字符.
注意到 byte_403000 是检查 0 到 0x27 也就是, 0 到 39.

0D 26 49 45 2A 17 78 44  2B 6C 5D 5E 45 12 2F 17
2B 44 6F 6E 56 09 5F 45  47 73 26 0A 0D 13 17 48
42 01 40 4D 0C 02 69

那么我们按照加密的思路, 进行解密即可

得到flag
R_y0u_H0t_3n0ugH_t0_1gn1t3@flare-on.com
```

![[Pasted image 20261107142012.png]]

![[Pasted image 20261107142019.png]]


题目

```
E:\ctf\reverse\[AFCTF 2018]欢迎光临
```

![[Pasted image 20261107142329.png]]


题目

```
E:\ctf\reverse\[AFCTF 2018]凯撒
```

![[Pasted image 20261107144407.png]]

```
是凯撒, 但是我们不知道 i, 所以我们从 1 到 17 爆破.

得到 flag
```

![[Pasted image 20261107144311.png]]



题目

```
E:\ctf\reverse\[BJDCTF 2020]Easy
```

```
在 main 的上面一个函数 ques

flag{HACKIT4FUV}
```

![[Pasted image 20261107155546.png]]



```
E:\ctf\reverse\[BJDCTF 2020]encode

找到了自定义的字典, 但是卡在 找不到这个密文

看题解得知, 这个flag是要通过异或得到的, 按照反编译的逻辑.

注意到第一个函数中 将 flag 原文传入, 那这个可能就是 加密flag函数.
但是这个好像是 strlen 函数的实现, 所以不是这个.

是sub_8048AC2, 还是 RC4 加密算法, 我们写个脚本, 或者debug 查看 值.
得到了密文 eyD4sN1Qa5Xna7jtnN0RlN5i8lO=, 就是 base64 换表, 两种方法, 在 cyberchef 里面直接更改加密, 或者写个脚本.

BJD{0v0_Y0u_g07_1T!}
```

![[Pasted image 20261107161148.png]]

![[Pasted image 20261107165038.png]]





```
E:\ctf\reverse\[CISCN 2023 初赛]babyRE
签到题
flag{o_shit_i_dont_know_that
```

![[Pasted image 20261107170018.png]]




```
E:\ctf\reverse\[FSCTF 2023]EZRC4

依旧 rc4, 在 cyberchef 里面 也可以, 写脚本也可以.

这里但是这里我的 cy 卡住了 一直用不了, 所以用 py
```

脚本

```python
def rc4_decrypt(ciphertext, key):
    s = list(range(256))
    j = 0
    for i in range(256):
        j = (j +  s[i] + key[i % len(key)]) % 256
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
```



题目

```
E:\ctf\reverse\[FSCTF 2023]signin

upx 脱壳, 注意到是简单的文本替换

写个脚本, 结束
FSCTF{it_is_really_obvious_to_find}

```

![[Pasted image 20261108104849.png]]

![[Pasted image 20261108105326.png]]



题目

```
E:\ctf\reverse\[FSCTF 2023]Xor

写个脚本
flag{This_is_a_easy_reverse}
```

![[Pasted image 20261108105456.png]]

![[Pasted image 20261108105754.png]]




题目

```
E:\ctf\reverse\[GDOUCTF 2023]Check_Your_Luck
这个公式, 解决需要函数 namp 或者 z3, 在比赛的环境工具里面没有说, 所以不写
```




题目

```
E:\ctf\reverse\[GDOUCTF 2023]doublegame

反编译后, 检查发现, 没有找 flag, 但是里面有
flag{aaasssddkkkooo}

这个是错的, 我们需要根据逻辑来.
在字符中找到了迷宫.

.rdata:000000014001D440	00000016	C	0 0 0 0     0     0 0
.rdata:000000014001D460	00000016	C	0 0 0 00000 00000 0 0
.rdata:000000014001D478	00000016	C	0 0               0 0
.rdata:000000014001D498	00000016	C	0 000 000 0 000 0 0 0
.rdata:000000014001D4B8	00000016	C	0 0     0 0 0   0 0 0
.rdata:000000014001D4D8	00000016	C	0 0 0 00000 000 000 0
.rdata:000000014001D518	00000016	C	0 0 0     0   0 0    
.rdata:000000014001D540	00000016	C	0     0 0 0 0 0 0 0 0
.rdata:000000014001D590	00000016	C	000 0 0 0 000 0 0 0 0
.rdata:000000014001D5B0	00000016	C	0 0 0 0 0 0 * 0 0 0 0
.rdata:000000014001D5D0	00000016	C	0 0000000 0 000 00000
.rdata:000000014001D600	00000016	C	@       0 0         0
.rdata:000000014001D628	00000016	C	0 0 0 0 0 00000000000

sub_140012CF0函数中, 找到了
我们想要的完整迷宫函数.

```

![[Pasted image 20261108145157.png]]

![[Pasted image 20261108145737.png]]

```
000000000000000000000
0 0 0 0     0     0 0
0 0 0 00000 00000 0 0
0 0               0 0
0 000 000 0 000 0 0 0
0 0     0 0 0   0 0 0
0 0 0 00000 000 000 0
0 0 0     0   0 0    
0 000 0 0 000 0 0 0 0
0     0 0 0 0 0 0 0 0
0 00000 000 000 0 0 0
0     0       0   0 0
000 0 0 0 000 0 0 0 0
0 0 0 0 0 0 * 0 0 0 0
0 0000000 0 000 00000
@       0 0         0
0 0 0 0 0 00000000000
0 0 0 0             0
000 0 00000 0 000 000
0         0 0   0   0
000000000000000000000

```

![[Pasted image 20261108150404.png]]

```
走完发现结果不对, 注意到   v14[4] = 48;
48 为 0, 这里将 v14[4] 改成了 '0', 我们就需要更新地图.


000000000000000000000
0 0 0 0     0     0 0
0 0 0 00000 00000 0 0
0 0               0 0
0 000 000 0 000 0 0 0
0 0     0 0 0   0 0 0
0 0 0 00000 000 000 0
0 0 0     0   0 0    
0 000 0 0 000 0 0 0 0
0     0 0 0 0 0 0 0 0
0 00000 000 000 0 0 0
0     0       0   0 0
000 0 0 0 000 0 0 0 0
0 0 0 0 0 0 * 0 0 0 0
0 0000000 0 000 00000
@   0   0 0         0
0 0 0 0 0 00000000000
0 0 0 0             0
000 0 00000 0 000 000
0         0 0   0   0
000000000000000000000

dddssssddwwwwddssddwwwwwwddddssaassddddwwwwddwwwwddd
md5加密得到flag
811173b05afff098b4e0757962127eac

但是不对, 我们接着往下看,
v4 ^= 0x1DC4u;
v4 = a1, 而 a1 的值我们不知道, 因为是是直接传参进来,
而又要要求 v24 = 13376013, 那么 a1 = 13376013 ^ 0x1DC4u;
那么 flag 为:
811173b05afff098b4e0757962127eac13371337

NSSCTF{811173b05afff098b4e0757962127eac13371337}
```

![[Pasted image 20261108151402.png]]

![[Pasted image 20261108151408.png]]





题目

```
E:\ctf\reverse\[GDOUCTF 2023]easy_pyc
pyc不做, 工具列表没说
```


题目

```
E:\ctf\reverse\[GDOUCTF 2023]Tea

反编译后, 发现第一个函数sub_1400113E8 就是输入,

我们得到了加密的数组, key 数组, 以及偏移量, 但是我们需要注意的是解密时 需要反着来.

这个题太难了, 我很大一部分都看题解来的.

HZCTF{hzCtf_94_re666fingcry5641qq}
```

![[Pasted image 20261108153839.png]]

![[Pasted image 20261108153900.png]]

![[Pasted image 20261108153923.png]]

![[Pasted image 20261108153936.png]]

![[Pasted image 20261108153944.png]]

![[Pasted image 20261108154034.png]]



题目

```
E:\ctf\reverse\[GFCTF 2021]wordy

里面有一段花指令, 我们需要将那些一个接一个的 nop掉, 也可以写脚本, 但是我的py环境没有装ida库, 所以我们使用别人的 wp.

这里可以使用大肥鱼给的脚本, 已收录, 学习中... // 2026.11.8_16点11分

将16进制编码头部改为90即可

GCTF{u_are2wordy}
```

```python
# 通用：批量 nop 花指令
import struct

path = r"E:\ctf\reverse\[GFCTF 2021]wordy\wordy"
data = bytearray(open(path, 'rb').read())
pat = b'\xeb\xff\xc0'        # 换成你遇到的模式

count = 0
i = 0
while True:
    j = data.find(pat, i)
    if j < 0:
        break
    data[j:j+len(pat)] = b'\x90' * len(pat)
    count += 1
    i = j + len(pat)

open(path.replace('.exe','') + '_patched', 'wb').write(data)
print(f"patched {count} 处")
```




题目

```
E:\ctf\reverse\[GWCTF 2019]xxor

稍微看了一下sub_400770, 要用 z3 或者 nump 解方程, 先跳过, 比赛用不了,
```

![[Pasted image 20261108161634.png]]

![[Pasted image 20261108161907.png]]




题目

```
不知道题名,

反编译发现逻辑非常简单, 

这里用到了 SMC, 就是程序自己修改逻辑的思路, 在 decode 中 对flag 异或了 186 次, 
我们从 16 进制编码中得到了 flag 的编码.

发现这不是我们想要的 flag, 注意到这是一段 16 进制编码, 并且在 main 中 有
if ( (unsigned int)((__int64 (__fastcall *)(char *, const char *, void *))flag)(s, "114514", &a) )

这个意思是 给 flag 解密内存 -> 赋予执行权限 -> 强制当作函数调用 -> 检验结果.
那么后面的 s, 114514, a的地址, 都是他的参数.

通过各种方式解码, 最后知道了 这是 机器码, 这里用 capstone 库, 得到了 汇编代码,

然后我们需要按照汇编代码的逻辑去解密, 首先我们找到了 a 的16进制编码.

那么写个脚本

得到 flag

NSSCTF{SMC_Is_So_Easy}
```

![[Pasted image 20261112172521.png]]

![[Pasted image 20261112172530.png]]

![[Pasted image 20261112172654.png]]

![[Pasted image 20261112173230.png]]

![[Pasted image 20261112173319.png]]





题目

```
E:\ctf\reverse\[HDCTF 2023]easy_asm

注意到下面有一个段16进制脚本
我们看一下16进制视图, 发现有一段明文
Not equal!$Equal!$XTSDVkZecdOqOu#ciOqC}m$

查看 汇编代码, 注意到 cl, 10h, 也就是 ^0x10

flag
HDCTF{Just_a_e3sy_aSm}
```

![[Pasted image 20261116113932.png]]

















