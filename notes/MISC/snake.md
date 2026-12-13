![[Pasted image 20260924133928.png]]
拿到文件

我们先对其进行检查

binwalk <文件名>
知道了其中的文件，
对其进行解压

binwalk -e <文件名>


![[Pasted image 20260924140629.png]]


得到了
cipher 和 key
![[Pasted image 20260924140845.png]]

其中key
![[Pasted image 20260924140908.png]]


感觉像是base64，解密得到
![[Pasted image 20260924140944.png]]

我们进行百度搜索这个问题

![[Pasted image 20260924141027.png]]

那密钥就是"Anaconda"


根据题解和ai提示，明白了这个是 Serpent（蛇） 加密
因为在题目名 snake（蛇） 和 图片 🐍 得到思路

还有种确认方法： 查看文件大小，如果是 16 的倍数 就确认了是 Serpent（蛇） 加密

![[Pasted image 20260924142659.png]]

48 是 16 的倍数，那么可以确定这就是 Serpent（蛇） 加密

	Serpent（蛇） 加密是分组密码
	它只接受 三种长度的 密钥
	16, 24, 32
	如果不够我们就需要往上补

例如 这道题 我们只有 "Anaconda" 字节为 8，我们需要向上补

写个循环或者使用库函数 b'Anaconda'.ljust(16, b'\x00')

那么脚本为
```python
from pyserpent import *

key = b'anaconda'

while len(key) not in (16, 24, 32):
    key += b'\x00'

with open(r"/home/kali/2026_ctf/CTF2/MISC/snake/snake/_snake.jpg.extracted/cipher", "rb") as f:
    ciphertext = f.read()

# 实例 = Serpent(密钥)
s = Serpent(key)

# s.decrypt(密文) 解密, 而 encrypt(明文) 为 加密 
plaintext = s.decrypt(ciphertext)

print(plaintext)
print(plaintext.hex())
```

