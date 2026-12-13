题目
```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=eb143da2-d262-46b4-9671-90c307857b0b)
镜子里面的世界
```

```
java -jar Stegsolve.jar
```

![[Pasted image 20261016082343.png]]

```
这里不展示尝试的过程。打开后打开Data Extract用选中lsb
并将 red 0, green 0, blue 0
```

![[Pasted image 20261016082507.png]]



题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=84589c09-0bc0-4076-89cd-fa742175eece)
你竟然赶我走
```

```
java -jar Stegsolve.jar
```

![[Pasted image 20261016082720.png]]

查看详细信息

![[Pasted image 20261016082748.png]]


题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=b797fb16-93d2-48c1-b624-9b0f21505f9d)
N种方法解决
```

exe文件，用ida打开，16进制

![[Pasted image 20261016085247.png]]

注意到开头是图片转16进制，那我们就使用html打开这个图片。

```html
<html>

    <body>

        <head>

            <title>index.html </title>

        </head>

    </body>

    <img src="data:image/jpg;base64,密文">

</html>
```

得到二维码后，用QR Research识别

![[Pasted image 20261016085544.png]]




题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=2bdfda65-99eb-4034-9368-328aa6474222)
zip伪加密
```

![[Pasted image 20261016091609.png]]

拿到文件，解压发现需要密码。

![[Pasted image 20261016091704.png]]

```
使用010打开，查看16进制视图
```

![[Pasted image 20261016091736.png]]

其中有

压缩文件数据区
```
50 4B 03 04 是头文件标记
14 00 解压文件所需 pkware 版本, 就是用新一点的解压软件才能解压
09 00 
	这个使用来判断有没有加密，四个数字，只对第二个数字有影响
	第二个数字为奇数 -> 加密
	第二个数字为偶数 -> 未加密

08 00 压缩方式
50 A3 最后修改文件时间
A5 4A 最后修改文件日期
```

压缩文件目录区
```
50 4B 01 02：目录中文件文件头标记  （0x02014b50）
1F 00：压缩使用的 pkware 版本
14 00：解压文件所需 pkware 版本
00 00：全局方式位标记（判断是否为伪加密）
08 00：压缩方式
5A 7E：最后修改文件时间
F7 46：最后修改文件日期
```

压缩源文件目录结束标志
```
50 4B 05 06：目录结束标记
00 00：当前磁盘编号
00 00：目录区开始磁盘编号
01 00：本磁盘上纪录总数
01 00：目录区中纪录总数
59 00 00 00：目录区尺寸大小
3E 00 00 00：目录区对第一张磁盘的偏移量
00 00：ZIP 文件注释长度
```

无加密
```
数据区的全局方式位标记为 00 00
目录区的全局方式位标记为 00 00
```
伪加密
```
数据区的全局方式位标记为 00 00
目录区的全局方式位标记为 09 00
```
真加密
```
数据区的全局方式位标记为 09 00
目录区的全局方式位标记为 09 00
```

这里我们不管是什么加密，都把他改为 00 就可直接解压 得到flag.

![[Pasted image 20261016093252.png]]

![[Pasted image 20261016093307.png]]



题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=30c3d5bb-3296-4786-8fac-1a46f759752b)
爱因斯坦
```

```
binwalk misc2.jpg
得知有个zip，解压出来
foremost misc2.jpg 或者 binwalk -e misc2.jpg
```

![[Pasted image 20261016095224.png]]

发现解压需要密码

![[Pasted image 20261016095249.png]]

![[Pasted image 20261016095541.png]]

找到了this_is_not_password，得到flag
![[Pasted image 20261016095615.png]]



题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=89dd385f-a895-4e91-ad09-7a3f19151423)
LSB
```

![[Pasted image 20261016101615.png]]

检查发现没有隐藏文件，我们根据题目找，发现lsb，那打开 Stegsolve.jar

![[Pasted image 20261016101713.png]]

```
尝试了非常多次，也没有找到信息。
根据题解使用zsteg工具，查找不同模式下的文件
zsteg <文件>
```

![[Pasted image 20261016101859.png]]

```
发现 有一个png 文件
 -E "模式" 
 > 1.png 保存到 1.png

zsteg -E "b1,rgb,lsb,xy" flag11.png > p1.png
```

![[Pasted image 20261016102101.png]]

QR检查

![[Pasted image 20261016102108.png]]




题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=c99d060f-ba8b-4803-a23e-52b4b8a34b68)
大白
```

![[Pasted image 20261016103540.png]]

```
89 50 4E 47 0D 0A 1A 0A 文件头标志
00 00 00 0D IHDR头块为13
00 00 02 A7 图像的宽 679
00 00 01 00 图像的高 256
```

![[Pasted image 20261016104326.png]]

```
注意到图片只有一半，我们可以修改高度，当然可以随便修改

直接给修改成0x1111，这是一个相当大的高度，必定会得到flag
```

![[Pasted image 20261016104653.png]]



题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=fa930d7d-e969-4891-b571-6615e28d1fce)
来首歌吧
```

![[Pasted image 20261016113022.png]]

打开Audacity

![[Pasted image 20261016113041.png]]

导入音频

![[Pasted image 20261016113206.png]]

![[Pasted image 20261016113221.png]]

```
其中左声道有摩斯密码，短的为'.' 长的为'-' 分隔用空格' '或者使用'/'(如果要使用'/'需要在分隔和在不同长短的密文之间添加'/')
	得到

...../-.../-.-./----./..---/...../-..../....-/----./-.-./-.../-----/.----/---../---../..-./...../..---/./-..../.----/--.../-../--.../-----/----./..---/----./.----/----./.----/-.-.

..... -... -.-. ----. ..--- ..... -.... ....- ----. -.-. -... ----- .---- ---.. ---.. ..-. ..... ..--- . -.... .---- --... -.. --... ----- ----. ..--- ----. .---- ----. .---- -.-.

在https://cyberchef.org/
Operations中搜From Morse
得到flag 
```



题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=1b398a3e-2f59-4034-bf03-8c404e28d793)
金三胖
```

![[Pasted image 20261016134622.png]]

逐个查看得到flag
![[Pasted image 20261016134713.png]]
![[Pasted image 20261016134703.png]]
![[Pasted image 20261016134652.png]]




题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=0079dc66-7e55-409c-b258-988a14f5ddff)
荷兰宽带数据泄露
```

今年好像不考这个，跳过




题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=d5968593-d7f8-4634-a204-af543c08b472)
被嗅探的流量
```

拿到文件，先查看协议分级

![[Pasted image 20261016141957.png]]

其中tcp占最多，而tcp中的MIME占82.3%，MIME是HTTP内部的一种数据封装类型。

所以我们找http，

![[Pasted image 20261016144005.png]]

![[Pasted image 20261016144028.png]]

![[Pasted image 20261016144100.png]]




题目
```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&category=MISC&solved=false&challenge=43dd6f65-ab5a-48f3-8284-ff1100cbfc73)
wireshark
```

![[Pasted image 20261016151153.png]]

```
tcp最多，其中的http有23%，那我们先看http和flag
```

![[Pasted image 20261016151255.png]]

```
有两个，我们先看第一个的tcp
```

![[Pasted image 20261016151338.png]]

```
发现flag和password，感觉这个password是flag，我们直接提交，结束这道题。
```

![[Pasted image 20261016151446.png]]

```
这是第二个包，结束
```



题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&category=MISC&solved=false&challenge=0f93dc12-d8a4-41e8-9642-f426d62da924)
数据包中的线索
```

![[Pasted image 20261016151724.png]]

```
这里面的tcp还是占大多数，其中的 http中的 line based text（纯文本内容） 占了 80%
还有UDP占了28%
过滤http
只剩下4个
```

![[Pasted image 20261016154009.png]]

```
第一个里面什么也没有
```

![[Pasted image 20261016153944.png]]

```
第二个里面得到了一堆base64编码，这里我们尝试解码，全是乱码。
这时我们注意到了，最上面客服端请求的是image/webp，那么我们大可以推断，这里我们需要去推断，他的base64是图片转base64，所以我们写一个html
```

```html
<html>
	<boad>
		<head>
			<title> index.html </title>
		</head>
	</boad>
	<img src="data:image/jpg;base64,密文">
</html>
```

![[Pasted image 20261016154509.png]]

```
得到flag
```

![[Pasted image 20261016154517.png]]




题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&category=MISC&solved=false&challenge=b7814ebb-eb81-4671-b771-578c19bd9309)
被偷走的文件
```

![[Pasted image 20261016154753.png]]

```
注意到，几乎都是ipv4，其中的UDP占了78%，udp里面的dns更是达到了53%，其次是data这个是wireshark未能进一步识别的包，ebonkey 是p2p文件共享协议，说明是电驴软件在向服务器查询“某个文件谁有”或者“有哪些文件” 的通信数据。

题目是让我们找文件，那我们肯定是要过滤ftp
```

![[Pasted image 20261016161140.png]]

![[Pasted image 20261016161155.png]]

![[Pasted image 20261016161233.png]]

```
有传输flag.rar，我们往从No.49往上找。
这时候可能你就会问了: 为什么往上找而不是往下找？
	那当然是因为我我们要找的是rar文件的开头，而不是结尾。

在No.48中找到了flag.rar
```

![[Pasted image 20261016161621.png]]

```
显示设置为原始数据，另存为flag.rar。

得到文件后发现需要密码，但是注意到这里是rar，而我们之前用010破解的是zip，所以我们只能爆破，或者再在里面找密码（pass）
```

![[Pasted image 20261016161913.png]]

```
这里我实在是爆破的太慢，用了别人的wp密码，得到flag
```



题目

```
另外一个世界
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=a5e89a43-1d7d-4f7c-994d-63d129f7ef05)
```

![[Pasted image 20261017083440.png]]

```
什么也没有，我们打开010注意到最后的编码有问题，
```

![[Pasted image 20261017083532.png]]

```
binary 转字符，得到flag
```



题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=6c535523-4bbe-4cfa-b630-2b9102f13fb4)\
乌镇峰会种图
```


![[Pasted image 20261017083759.png]]

![[Pasted image 20261017083804.png]]




题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=3774cd00-00ab-44ee-abbf-a3b44cadd255)
基础破解
```

```
这个题只能暴力破解，这里使用基础工具john
	先用 rar2john 把hash值提取出来
		rar2john *.rar > hash.txt
	
	再用 john --mask='?d?d?d?d' 去攻击, 这4个?d代表0000到9999的所有组合.
		john --mask='?d?d?d?d' hash.txt
	
	最后用 john --show hash.txt
		得到密码

如果压缩包是zip的, 可以用zip2john提取hash值, 然后再进行john爆破
```

![[Pasted image 20261017085834.png]]

```
base64解码
```

![[Pasted image 20261017085952.png]]




题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=cf309045-d3f7-4d2c-9089-322fd03e5fc0)
voip
```

![[Pasted image 20261017093452.png]]

```
real-time transport control protocol
实时传输控制协议
也就是语音通话那些，对时间要求比较严格的数据包，那么我们可以
打开 电话->VOIP 或者 电话->rtp->rtp流
监听这些数据包中的音频
```

![[Pasted image 20261017093808.png]]

```
这里他念的就是 flag 我没听出来，
使用了wp的flag
```



题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=ea6b8c01-71ff-4613-b140-37ffce37c209)
小明的保险箱
```

```
检查
binwalk 
binwalk -e 提取
```

![[Pasted image 20261017101226.png]]

```
rar2john filename > hash.txt
已知是四位密码，所以写四个?d
john --mask='?d?d?d?d' hash.txt
--show 查看结果
john --show hash.txt
```

![[Pasted image 20261017101309.png]]



题目
```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=571cbbba-501c-4f75-b94b-5b9635ee36d3)
ningen
```

```
还是同类型题，不过是改成了zip2john

zip2john *.zip > hash.txt
john --mask='?d?d?d?d' hash.txt
john --show hash.txt
unzip *.zip 8368
得到flag
```

![[Pasted image 20261017103053.png]]

![[Pasted image 20261017103749.png]]



题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=6ba7aaee-2127-48e2-a73a-081b2a7b6eb4)
梅花香之苦寒来
```

```
检查，没东西好像，打开stegslove发现查看不了详细信息
```

![[Pasted image 20261017104316.png]]

![[Pasted image 20261017104408.png]]

```
010打开后注意到最后有一个FF D9这代表者jpeg的结束编码，
而下面还有一堆，所以我断定下面这些编码中有东西
```

![[Pasted image 20261017181157.png]]

```
复制下来，然后放到txt，写个脚本进行数据解码，因为都是二进制。
然后得到坐标，用PIL和re库绘制图片得到二维码。
其文件在CTF2/MISC目录下
```

![[Pasted image 20261017204554.png]]

```
QR扫码，即可
```

![[Pasted image 20261017204648.png]]





题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=a44fbf2a-4ae3-4fa0-9590-e818a3730adb)
隐藏的钥匙
```

![[Pasted image 20261017205626.png]]

```
binwalk 检查，发现里面还有一个数据，我是用foremost提取出来发现没有flag
foremost能不能使用未知，所以我后面会减少使用这个工具的频率
```

![[Pasted image 20261017205814.png]]

![[Pasted image 20261017205822.png]]

![[Pasted image 20261017205834.png]]

```
再次检查发现没有多余的信息，重新开始分析，使用stegsolve, 
在尝试查看文件信息时依旧卡死，所以使用010
```

![[Pasted image 20261017210017.png]]

![[Pasted image 20261017210028.png]]

```
在010中找到了jpeg文件结束符的16进制编码，FF D9
那么后面的数据就都是另一个图片的了，其中我们注意到后边的ascii编码中有flag的bsae64，解码，end
```



题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=79b84aa1-5857-4cb8-af58-17281ff07fc1)
文件中的秘密
```

![[Pasted image 20261017210947.png]]



题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=614aab98-9622-454a-aa08-3652b55c3870)
假如给我三天光明
```

```
没思路看了wp
我明白了使用过盲文来解密，从图片中得到了密码
```

![[Pasted image 20261017213223.png]]

```
得到密码, kmdonowg,
得到音频后, 明白是摩斯密码,
```

![[Pasted image 20261017215425.png]]

```
-.-. - ..-. .-- .--. . .. ----- ---.. --... ...-- ..--- ..--.. ..--- ...-- -.. --..

-.-. - ..-. .-- .--. . .. ----- ---.. --... ...-- ..--- .. --.. ..--- ...-- -.. --..
写了两遍还以为写错了，因为得到的明文里面有一个'?’
CTFWPEI08732?23DZ
尝试了几次不行，看了wp，发现需要将ctf去掉，然后转小写
ctfwpei08732?23dz
wpei08732?23dz
```




题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=9098df2b-d46a-4006-8185-2db4f134b5d4)
九连环
```

```
拿到文件检查解压
```

![[Pasted image 20261018092411.png]]

```
发现要密码，放到010检查
这里要用到"zip伪加密"这道题的知识点
```

![[Pasted image 20261018093736.png]]

```
检查数据区，注意到这里的 加密方位标记为 00 08
```

![[Pasted image 20261018094401.png]]

```
把目录区的加密标识改为与数据区一致, 00 08
得到
```

![[Pasted image 20261018094456.png]]

```
这里要使用steghide
steghide extract -sf "你的.jpg地址"
```

![[Pasted image 20261018094629.png]]

```
将其输入后解压压缩包得到flag
```




题目
```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=a573a0e5-b01f-440a-8a9a-5af8705092af)
菜刀666
```

得到文件后，检查用binwalk得到了其中包含一个zip，解压出来得到flag

![[Pasted image 20261018204759.png]]

```
其中tcp占100%，那我们一组一组看...最后在第7组找到了有用信息
```

![[Pasted image 20261018204934.png]]

```
注意到后面的z2是16进制图片编码，我们用Cyberchef, from hex并下载，得到.jpeg
```

![[QQ_1792328416201.png]]

解压数据包得到zip, 输入密码得到flag




题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&challenge=9048731a-863e-4fe3-8b94-dbfb4289f706)
秘密文件
```

```
检查发现有一个有rar, 提取出来然后尝试找到密码，但是没有找到。
爆破发现时间太长，看了别人的wp注意到是自己虚拟机配置较弱，没有办法有效爆破，所以使用别人的密码，

```

![[Pasted image 20261019083042.png]]

![[Pasted image 20261019083057.png]]

![[Pasted image 20261019083128.png]]




题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&challenge=d3597dcd-791d-432f-960b-d21eaab64f10)
神秘龙卷风
```

```
题目提示，这里使用4位数字，我们尝试爆破，得到密码发现在kali中解压不了，那么我们在win上尝试解压，得到密文，
```

![[Pasted image 20261019084603.png]]

![[Pasted image 20261019084655.png]]

```
但是这里就没思路了，看来别人的得知要使用brainfuck，得到flag
```




题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&challenge=dd250df6-9bad-44c4-a319-4a7a294f3c68)
面具下的flag
```

```
检查解压得到zip, 需要密码先检查发现是伪加密
```

![[Pasted image 20261019094330.png]]

![[Pasted image 20261019094319.png]]

```
得到.vmdk, 用7z x .vmdk解压得到一堆文件和密文
```

![[Pasted image 20261019094451.png]]

![[Pasted image 20261019094504.png]]

```
拼接得到flag
```


题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&challenge=5bbee6b2-31fe-4979-9dd3-c7b6000b6261)
greatescape
```

![[Pasted image 20261019101807.png]]

```
TLS传输层安全协议，那么这些包大部分都是加密的，我们的思路就是找到密钥，解码https，再找flag
```

![[Pasted image 20261019101936.png]]

![[Pasted image 20261019102028.png]]

```
在 eq 18 找到 ssc.key, eq 19 找到密钥, 并将其保存到本地， 然后解码
edit -> preferences... -> ...

```

![[Pasted image 20261019102222.png]]

![[Pasted image 20261019102242.png]]


![[Pasted image 20261019102315.png]]

![[Pasted image 20261019102333.png]]

```
传入后就可以开始找flag， 最后在 eq 55 或者 eq80 找到 flag

```

![[Pasted image 20261019102542.png]]




题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&challenge=caa44a13-700b-4a09-b6c4-cdcc71eb5b56)
john-in-the-middle
```

![[Pasted image 20261019105204.png]]

```
注意到有很多http包，我们可以将文件导出来，得到详细文件
```

![[Pasted image 20261019105324.png]]

```
选 htttp 导出
```

![[Pasted image 20261019105447.png]]

![[Pasted image 20261019105507.png]]

```
注意到了有一个 logo.png 我们将其放到stesolve中查看详细的图片信息，
注意到在不同的通道下会得到flag
```

![[Pasted image 20261019105613.png]]




题目
```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&category=MISC&solved=false&challenge=26493d7f-2c48-4226-9b28-8a35ecd37010)
[BJDCTF2020]藏藏藏
```

![[Pasted image 20261019204542.png]]

![[Pasted image 20261019204552.png]]

![[Pasted image 20261019204601.png]]

![[Pasted image 20261019204615.png]]



题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&category=MISC&solved=false&challenge=50f33d2c-e1b7-4864-8eb3-88f6c4cb27d6)
后门查杀
```

```
在 /html/include/include.php
```

![[Pasted image 20261019210245.png]]



题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=982636e4-8fa3-4d96-95f8-34a87290e2ef)
黑客帝国
```

```
打开文件，发现好像全是16进制，放入到010 选择导入16进制
```

![[Pasted image 20261021180522.png]]

```
注意到数据开头是rar，那么导出rar，解压
需要密码，爆破得到 3690
得到png图片，发现图片打不开，放到010得到
```

![[Pasted image 20261021181223.png]]

```
正常的 png 十六进制编码是
	头
		89 50 4E 47
	尾
		AE 42 60 82

正常的 jpg 十六进制编码是
	头
		FF D8 FF
	尾
		FF D9

```

![[Pasted image 20261021181612.png]]

```
所以这里的头部编码是 png 89 50 4E 47 ，尾部编码却是 jpg FF D9
```

![[Pasted image 20261021181858.png]]

```
我们把头部替换为 FF D9 FF jpg 的16进制头部编码

但是有一个问题：
    为什么在图片的16进制编码中，把头部编码改为jpg的可以，但是把尾部编码改为png的却会报错？

答：
	头部和尾部解析方式不同，头部就会先被识别成什么格式，但是如果改尾部，这会导致严格校验CRC不通过。
```




题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=c35ae62b-9455-46f9-b230-4c53a2470234)
webshell后门
```

```
用 D 盾扫描直接找
```



题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=7dcdd2be-0c6e-4c99-945b-e3b90f64c5a2)
谁赢了比赛？
```

```
binwalk得到压缩包， 爆破得到密码，
得到gif，还一个txt (里面没用)，
gif逐帧查看得到假flag，然后把这个图保存为png，
```

![[Pasted image 20261021201844.png]]

```
切换通道 得到 维码
```

![[Pasted image 20261021202009.png]]

```
扫码得到flag
```




题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=81671f3e-1720-4762-94c8-3fa9c006c83e)
很好的色彩呃？
```


```
题解
[BUUCTF：很好的色彩呃？-CSDN博客](https://blog.csdn.net/mochu7777777/article/details/110005093)
```




题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=5b5cca43-ca5c-43dd-9904-0c0ff6dda383)
[BJDCTF2020]你猜我是个啥
```

![[Pasted image 20261021203059.png]]

```
注意到开头是png，所以我们改成.png，发现这个二维码，结果是假的
```

![[Pasted image 20261021202953.png]]

```
	这个是真flag
```

![[Pasted image 20261021203022.png]]



题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=c67d84ca-d43a-488b-a5ce-2e9e2514414b)
小易的U盘
```

![[Pasted image 20261021203821.png]]

ida 打开 32得到flag

![[Pasted image 20261021203949.png]]





题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=7a3cb161-1fca-48ff-87da-c254de9ddbf6)
[BJDCTF2020]一叶障目
```

![[Pasted image 20261022092534.png]]

```
0x0c(12) 到 0x1c(29) 

我们这里要使用这段 16 进制编码 进行 爆破, 但是不能直接修改 高和宽
这会导致 图片乱码 所以， 我们要将 其在内的16进制编码都包含，然后再进行编码修改
这一段的分布格式：
49 48 44 52 是字符串 IHDR 也就是 PNG 文件的头控制块
00 00 01 41 图片的宽
00 00 03 4C 图片的高
08 位深度 就是单个通道的 色位数 此时为 8 位
06 颜色类型 图片的色彩形式 6 为 RGBA 
00 压缩方式 规范固定为 0
00 波滤器方式 规范固定为 0
00 隔行扫描方式 规范固定为 0
```

![[Pasted image 20261022093239.png]]

```
我们还需要CRC32校验码
0x1d(29) 到 0x20(33)
使用大端序, 将 4 字节转换为 无符号整数
```

```
然后我们需要设置 上限 4096
逐个枚举， 并将 其打包成大端序 >i
例如 321 会打包成 \x00\x00\x01\x41

然后将猜出来的 宽高写入 不修改别的
最后重新计算一次 crc32校验码 再重新写入
写入之前将结果 与之前的 crc 校验码进行对比

脚本存在目录下
```

![[Pasted image 20261022095626.png]]
![[Pasted image 20261022095646.png]]

```
修改得到flag
```

![[Pasted image 20261022095736.png]]




题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=187b724f-0a9e-4901-9b38-5498714e5c0e)
刷新过的图片
```


```
这个要用到 f5 隐写工具， 但是这个工具比赛的时候应该不能用
所以跳过
```



题目
```
[陇剑杯 2021]内存分析
```

```
(1)
```

![[Pasted image 20261023085848.png]]

```
分析windows的镜像就需要这个，我们得到了 
windows.info
```

![[Pasted image 20261022200231.png]]

```
NtMajorVersion  6
NtMinorVersion  1
所以版本为 7

windows.lsadump.Lsadump
从镜像中提取 LSA 机密 也就是敏感信息
```

![[Pasted image 20261022200625.png]]

```
flag{W31C0M3 T0 THiS 34SY F0R3NSiCX}
```

```
(2)
```

![[Pasted image 20261023085901.png]]

```
vol.exe -f Target.vmem filescan | findstr CTF
查询关于CTF字段的文件
```

![[Pasted image 20261023090236.png]]

```
注意到这个是华为手机品牌，那我们确定了这是 HUAWEI 的手机品牌

vol.exe -f Target.vmem filescan | findstr HUAWEI
专门查找 HUAWEI 字段的文件
```

![[Pasted image 20261023090630.png]]

```
注意到 0x7fe72430 中含有 images 文件 这和题目中要找的 图片文件相符, 将其提取到文件中解压

vol.exe -f Target.vmem -o ./1 windows.dumpfiles --physaddr 0x7fe72430
```

![[Pasted image 20261023092555.png]]

```
这里要用到华为的文件恢复工具，并且密码是上一个题的Flag
W31C0M3_T0_THiS_34SY_F0R3NSiCX

python kobackupdec.py -vvv W31C0M3_T0_THiS_34SY_F0R3NSiCX "E:\ctf\tools\Volatility\1\HUAWEI P40_2021-aa-bb xx.yy.zz" "E:\ctf\tools\Volatility\1\solve_1"

第二个输出路径必须是不存在的
```

![[Pasted image 20261023093651.png]]



题目

```
[[蓝帽杯 2022 初赛]计算机取证 - CTF 题目 - NSSCTF](https://www.nssctf.cn/problem/2445)
```

![[Pasted image 20261023102215.png]]

```
(1)
.dmp 是内存镜像文件
.E01 磁盘镜像
```

```
hashdump 查看 账号密码的 hash 值
vol.exe -f "文件.dmp" windows.hashdump
```

![[Pasted image 20261023100113.png]]

```
得到后密文后，我们要知道，在windows vista系统后，默认的密码存储就是NTLM hash 类型， 所以在这里面参数为 -m 1000  .
以及爆破是我们可以使用的 爆破方式
-a <值>
0        字典攻击 我们要写成 hashcat -m 1000 -a 0 密文 字典
3        掩码攻击 这里我们要设置密码长度和类型 但是我们不知道密码多长和是什么类型，所以在不知绕任何信息的情况下我们只能尝试，先尝试 小写 7 位字母, 然后再尝试给他加上下限 
		 hashcat -m 1000 -a 3 密文 ?l?l?l?l?l?l?l
		 ... -a 3 密文 ?l?l?l?l?l?l?l --increment increment-min=6 increment-max=10

我在这里用了两个
hashcat -m 1000 -a 0 7f21caca5685f10d9e849cc84c340528 rockyou.txt

...
Speed.#01........:  4636.0 kH/s (0.15ms) @ Accel:1024 Loops:1 Thr:1 Vec:8
Recovered........: 0/1 (0.00%) Digests (total), 0/1 (0.00%) Digests (new)
Progress.........: 14344385/14344385 (100.00%)
...
没有成功


hashcat -m 1000 -a 3 7f21caca5685f10d9e849cc84c340528 ?l?l?l?l?l?l?l

...
Speed.#01........:   158.1 MH/s (12.83ms) @ Accel:1024 Loops:1024 Thr:1 Vec:8
Recovered........: 1/1 (100.00%) Digests (total), 1/1 (100.00%) Digests (new)
Progress.........: 2481258496/8031810176 (30.89%)
...
成功了

hashcat -m 1000 -a 3 7f21caca5685f10d9e849cc84c340528 --show
7f21caca5685f10d9e849cc84c340528:anxinqi

那么flag{anxinqi}
```


![[Pasted image 20261023102229.png]]

```
(2)
查看进程
vol.exe -f "路径.dmp" windows.pslist
```

![[Pasted image 20261023102958.png]]

```
flag{2192}
```


![[Pasted image 20261023103110.png]]

```
(3)


```




题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=1eb2fe3f-9874-4667-87c0-45573dddeb9e)
[GXYCTF2019]佛系青年
```

```
发现这个压缩包解压需要密码，但是还是能解压出来东西，
说明是一个伪加密，放到010看看数据区和目录区的加密标志。
```

![[Pasted image 20261023172113.png]]

```
注意到这里不一致，改为00 00
再次解压得到 fo.txt
```

![[Pasted image 20261023172551.png]]

```
注意到这可能是某种加密方式
[与佛论禅](https://www.keyfc.net/bbs/tools/tudoucode.aspx)
```

![[Pasted image 20261023172613.png]]





题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=d121bb1d-14f2-49cf-a2f4-b487c2f1bad2)
[NewStarCTF 2023 公开赛道]流量！鲨鱼！
```

```
是一个流量包，先看一下有哪些协议的包。
注意到
```

![[Pasted image 20261023183807.png]]

```
注意到http下的文本类型的包很多，那么就说明这个流量包里面有很多文本文件，
这里有两种方法

一：
	binwalk -e 文件
	可以提取出binwalk可以识别的文件
二：
	如下：
```

![[Pasted image 20261023184244.png]]

![[Pasted image 20261023184257.png]]

```
save all 即可

如果要更详细更全的文件就用ws自带的，反之就用binwalk，
得到文件后
```

![[Pasted image 20261023184410.png]]

```
(经历了不知道多少次的查询)
注意到C85DC压缩包解压后得到的文本中有base64编码，解码得到
ZmxhZ3tXcmkzNWg0cmtfMXNfdTUzZnVsX2I3MmE2MDk1MzdlNn0K
再次进行base64解码得到flag

(ZmxhZ3tXcmkzNWg0cmtfMXNfdTUzZnVsX2I3MmE2MDk1MzdlNn0K, 刚开始以为这是md5加密或者是hax加密，结果不是我就又回到数据包里面找，因为再C7783中得到了eq80的信息，没想到要二次解码)
```

![[Pasted image 20261023184726.png]]



题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=e9a13031-e440-43ac-a8c1-4f8c3d086050)
[BJDCTF2020]纳尼
```

```
gif文件打不开，我想到了是16进制编码有问题，但是没思路。
这里发现没有gif 文件头编码 
gif 16进制编码
头
	47 49 46 38
尾
	3B

插入字节：
```

![[Pasted image 20261023191637.png]]

![[Pasted image 20261023191650.png]]

```
我只摸索出一个一个插入。
得到动图就放到 Stegsolve 看，得到base64编码
```

![[Pasted image 20261023191804.png]]

![[Pasted image 20261023192021.png]]





题目

```
[BJDCTF2020]just_a_rar
```

```
解压得到压缩包，再解压得到了提示

 E:\ctf\CTF2\MISC\[BJDCTF2020]just_a_rar\23 的目录
 ......
 2016/07/27  09:58            96,752 4位数.rar
 ......

rar2john 文件 > hash.txt
john --mask='?d?d?d?d' hash.txt
john --show hash.txt
2016
```

![[Pasted image 20261023193628.png]]




题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=457db99b-f469-4463-91a0-4b2ce359c8d7)
[HBNIS2018]caesar
```

![[Pasted image 20261024203048.png]]

```
凯撒移位加密，那么我们只要枚举所有的移位次数即可
```

![[Pasted image 20261024203145.png]]

```
flag{flagiscaesar}
```




题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=1c46a1e5-3129-4be8-9bde-09f5a7182f64)
[BJDCTF2020]鸡你太美
```

```
得到一个gif和一个打不开的gif
用010提取正常的gif头部编码，
47 49 46 38

然后插入到非正常的头部，得到flag
```

![[Pasted image 20261024204444.png]]

```
注意这里不能写
	zhi-yin-you-are-beautiful
而是
	zhi_yin_you_are_beautiful
```




题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=5e4ee0a4-bce9-4bc5-9b6e-0d6791ccf4b0)
[SWPU2019]神奇的二维码
```

![[Pasted image 20261024211216.png]]

```
扫码得到错误的flag， 丢到binwalk 后分析得到文件 -e 解压。

然后将文件注意查看得到了一个超极长的密文和一个没有什么用的图片
```

![[Pasted image 20261024211409.png]]

```
全部分析完之后得到这些文件，其中的18394.rar打不开，有密码，
根据题解得知，这个flag密文是base64多重加密
```

![[Pasted image 20261024211522.png]]

```
将其迁址至txt方便py读取
```

![[Pasted image 20261024211955.png]]

```
20次base64解码得到密码，
得到mp3文件，依旧摩斯密码
```

![[Pasted image 20261024214052.png]]

![[Pasted image 20261024214059.png]]

![[Pasted image 20261024214149.png]]

```
end
```






```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=8590662d-a8c9-49e1-a3f2-3e127ed0897f)
派大星的烦恼
```

```
检查发现没有隐藏文件, 说明先做在文件本身上.
```

![[Pasted image 20261025212818.png]]

```
发现在16进制编码中都是一样的, 并且没有在文件信息中得到别的东西.

```

![[Pasted image 20261025213131.png]]

![[Pasted image 20261025213437.png]]

```
从题目信息中得知在0x22的位置上可能存在信息, 直接搜索16进制编码的"22"
```

![[Pasted image 20261025213516.png]]

```
这里没思路看题解: [(*´∇｀*) 欢迎回来！](https://www.cnblogs.com/WXjzc/p/16095984.html)

先读密文 -> 0x22 转为 0 -> 8 位分一组 -> 将这 8 位进行逆序排列 -> 转10进制 -> 转16进制(注意补零)
-> 转16进制为ascii字符
```

![[Pasted image 20261025220159.png]]

```
flag{6406950a54184bd5fe6b6e5b4ce43832}
```




题目
```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&category=WEB&difficulty=Easy&solved=false&challenge=64d6fe45-d571-4d8b-8ab4-9e343cf6450a)
百里挑一
```

![[Pasted image 20261027175735.png]]

```
注意到这里的数据比较多, 尝试将数据导出

得到文件后, 
exiftool * | grep flag
得到 前半段flag
```

![[Pasted image 20261027180349.png]]

```
在 114 层的 包中找到了 flag的后半段
```

![[Pasted image 20261027175644.png]]





题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&category=WEB&difficulty=Easy&solved=false&challenge=101cd6f5-0638-4993-97bf-7b0202aecb34)
[SWPU2019]我有一只马里奥
```

![[Pasted image 20261027181101.png]]

```
运行文件得到 1.txt,
需要使用 notepad 1.txt:flag.txt
查看1.txt的隐藏备用数据流, 打开flag.txt的隐藏内容
```





题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=b593d023-68a9-418b-b978-5205a0f65591)
Youngter-drive
```










题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&category=CRYPTO&difficulty=Easy&solved=false&challenge=cb1ac059-a708-4f10-9c73-e2dfc4909ac0)
我吃三明治
```

![[Pasted image 20261028140902.png]]

```
在图片的16进制编码中, 找到了 base32的编码, 解码得到flag
```




题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&category=CRYPTO&difficulty=Easy&solved=false&challenge=3b77514b-a7dd-4cd6-a613-6bbe41b58a0e)
[SUCTF2018]single dog
```

![[Pasted image 20261028141802.png]]

```
在 010 中没有找到信息, 用 binwalk 得到了一堆颜文字加密,
使用 AAencode 解码, 得到flag
```

![[Pasted image 20261028141750.png]]

![[Pasted image 20261028141949.png]]




题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=40ac566d-f0df-4871-a4d4-da690029051c)
[ACTF新生赛2020]base64隐写
```


```
得到一个txt和一个图片, 先看图片, 查看后没有发现任何有用信息.
txt 中则是一些base64加密, 而且是二次加密, 得到了逻辑全无的代码.
```

![[Pasted image 20261029092051.png]]

![[Pasted image 20261029092106.png]]

```
没有思路, 根据题解的得知, 是 base64 隐写,
需要在每行的base64后的padding字符中提取出低位bit, 转成ascii -> flag.

掩码推导
== 藏 4 位, 2^4 - 1 = 16 - 1 = 15
= 藏 2 位, 2^2 - 1 = 4 - 1 = 3
```

![[Pasted image 20261029093532.png]]





题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=b035a6e6-0a85-4086-a408-6928c1b6900f)
粽子的来历
```

```
得到了4个doc文件, 但是无法正常打开, 在010中注意到FFFF中有一段异常16进制编码.
```

![[Pasted image 20261029095026.png]]

![[Pasted image 20261029095114.png]]

```
将其与周围编码一致, 得到了可以正常打开的文件.
```

![[Pasted image 20261029095137.png]]

```
4个文件没有给任何信息, 我们注意到这几段的行距都不一样, 将每个记录下来得到编码

A
1.5 1 1 1.5 1.5 1 1.5 1 1 1 1.5 1
100110100010
287b8ceed1c89f1eb1082b3076b7a321

B
1.5 1 1.5 1 1.5 1 1 1.5 1 1 1.5 1.5
101010010011
59f3bfe7c1e00ba34e4558cf295544bc

C
1.5 1 1 1.5 1 1 1.5 1 1 1 1 1.5 
100100100001
d473ee3def34bd022f8e5233036b3345

得到 flag
```




题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=89baf900-c341-4382-b2bd-8d4ebe566ac0)
USB
```

```
得到了rar 和一个 key.ftm
其中 233.rar 我们发现无法正常解压, 在 010 中打开 将其中固定
```

![[Pasted image 20261029103132.png]]

```
将 7A 改为 74 即可正常解压, 其中的原理 放到了 16进制编码文档中.
解压得到了, flag.txt 和 一个 233.png
```

![[Pasted image 20261029103314.png]]

```
在 Bule plane 0 中得到了 二维码, 扫描得到了 密文.

发现不是flag, 查看题解得知, 需要维多利亚解码, 但是需要密钥, 这里只能猜.

没有思路根据题解得知, 密钥为 xinan
```

![[Pasted image 20261029103339.png]]

![[Pasted image 20261029103501.png]]

```
尝试提交发现这仍然不是真的 flag, 根据题解得知, 这是栅栏加密, 解码得到flag
```

![[Pasted image 20261029103600.png]]




题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=561b199a-8e9c-4b9f-a889-4a602f0e35d0)
[SWPU2019]伟大的侦探
```

```
得到文件 zip 尝试解压发现需要密码, 得到了 一个 密码.txt
但是是乱码, 根据题解得知, 在 010 中打开并将文件的编辑模式设置为 EBCDIC(B)
```

![[Pasted image 20261029104327.png]]

```
得到了密码  wllm_is_the_best_team!, 解压得到图片
```

![[Pasted image 20261029104546.png]]

```
没思路看题解得知, 
出自于《福尔摩斯探案集》跳舞的小人, 有密码对照表
```

![[Pasted image 20261029104648.png]]

```
这里直接用 wp, iloveholmesandwllm, 得到flag
```




题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=eb388953-8ddf-46e3-8614-2b4a54c7e3fb)
[HBNIS2018]低个头
```

![[Pasted image 20261029105258.png]]

```
键盘加密 
EWAZX = 'C', RTY TGB = 'T', IJN IO KL = 'F'
CTF
```






题目

```
[BUUCTF [GXYCTF2019]SXMgdGhpcyBiYXNlPw==题解之Python脚本Base64隐写解密-开发者社区-阿里云](https://developer.aliyun.com/article/1404140)
[GXYCTF2019]SXMgdGhpcyBiYXNlPw==
```

```
得到了 base64 文本, 解码发现没有有用的信息, 注意到可能是base64隐写, 
将 = 后面的字节去低位 拼写得到flag
```

![[Pasted image 20261029114549.png]]

```
还是和前面的哪个题一样(具体是哪个, 我忘了), 得到 flag
```






题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=609d5754-cd53-4771-9b6b-45ee9d9f84e9)
喵喵喵
```

```
得到文件, 发现是一个 png, 打开 Stegsolve 发现在 lsp 中的最后一个的通道中有一个 png 图片
```

![[Pasted image 20261029115602.png]]

```
save binb保存为 .png 来, 但是无法打开, 010 查看发现是 在文件头的16进制编码中 有多余字符, 删去得到了半截的 二维码
```

![[Pasted image 20261029115749.png]]

![[Pasted image 20261029115729.png]]

![[Pasted image 20261029115759.png]]

```
这个时候我们要使用正确的宽和高, 来得到完整的 二维码
写了一个脚本, 放到了当前目录下, 得到了正确的 宽和高
```

![[Pasted image 20261029122006.png]]

![[Pasted image 20261029121558.png]]

```
发现是一个网盘文件
```

![[Pasted image 20261029121654.png]]

```
得到了 flag.txt 文件, 这个文件实际上是一个 NTFS 隐写, 我们需要用到 NtfsStreamsEditor2 这个工具.
但是这个工具并不是可以在比赛中的, 所以我就简单过一下这道题, 这里用了别人的wp
是已经提取出来并且反编译完的pyc文件
```

![[Pasted image 20261029183402.png]]

```
按照加密的逻辑, 是先将字符进行异或, 然后再进行判断 奇偶数, 最后在进行逆序输出.

那我们的解密思路:
先逆序 -> 然后判断奇偶数 -> 最后进行异或
```

![[Pasted image 20261029183452.png]]

```
得到 flag
flag{Y@e_Cl3veR_C1Ever!}
```






题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=661732d8-099e-4966-8b91-d4b12337d436)
[GUET-CTF2019]虚假的压缩包
```

```
得到文件后 是两个压缩包, 打开发现里面需要密码, 但是没有任何提示, 说明我们需要爆破或者是伪加密.

我们先分析 真.zip 发现, 这个里面好像不是伪加密, 尝试了很多了失败了, 尝试 假.zip 发现是伪加密, 一更改 16进制编码 就得到了 正确的编码, 打开得到线索,

```

![[Pasted image 20261029184906.png]]

```
注意倒是一个密码的题, 解码 的结果是 26 , 公式也就是 26 = pow(e, d, n)
知道了 n = 33, 那么 p 和 q 的值也只有那几个我们逐个尝试即可知道结果.
```

![[Pasted image 20261029185314.png]]

```
得到 5
以为是密码, 但是不行. 看到题解上的wp都是可以解压的, 尝试了一些方法, 发现还是不行, 所以, 后面直接使用别人的wp

得到图片, 发现图片的宽和高被更改了, 我们需要将其改变
```

![[Pasted image 20261029190643.png]]

![[Pasted image 20261029190559.png]]

```
得到提示, 需要 ^5, 但是没有别的信息, 说明是要^5另一个文件cipher.

读取文件, 然后枚举每个字符, 将其从16进制转换为 10 进制 进行 ^ 5, 然后 再将其hex(转换成16进制), 注意这里别忘了是 [2:] 两位两位的
```

![[Pasted image 20261029191123.png]]

```
得到flag
```
![[Pasted image 20261029191137.png]]






题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=d52e1993-49e9-46e5-9813-054c8fc8824a)
我爱Linux
```

```
检查了16进制编码发现没有什么问题, 检查一下也没有隐藏文件.
没思路, 根据题解得知, 知道了这个文件中 FF D9 是jpeg 文件的结束标识符, 那么后面文件就是别的格式文件, 我们需要将文件解析出来.
得到文件后, 题解讲述该文件为 序列化文件, 我们将文件用py读取后, 输出即可.
这个序列化 是pickle 序列化, 所以脚本也要对其进行pickle反序列化.
```

![[Pasted image 20261029195151.png]]

```
得到了一堆坐标, 那么我们就编写脚本绘制即可
```

![[Pasted image 20261029195257.png]]

![[Pasted image 20261029195237.png]]

![[Pasted image 20261029194425.png]]

![[Pasted image 20261029194438.png]]

![[Pasted image 20261029195040.png]]

```
得到flag
flag{a273fdedf3d746e97db9086ebbb195d6}
```




题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=5bfa9ffc-866d-4b90-90c5-625fa732b483)
[ACTF新生赛2020]outguess
```

![[Pasted image 20261030210540.png]]

```
解码得到
abc

outguess -k 'abc' -r mmm.jpg flag.txt 

这里就不装环境了直接用别人的wp
```

![[Pasted image 20261030211119.png]]





题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dall&challenge=7236eae4-9ca8-4eb7-9a09-343ad87ffeee)
穿越时空的思念
```

```
提取音频然后morce转码, 不对的话就多听几遍, 多试试.
```

![[Pasted image 20261031085717.png]]




题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=44f09917-28dc-46b0-9614-69ce8b75198c)
zip
```

```
解压得到了一堆zip, 每个文件只有1kb且都有密码.
知道了这是需要 crc爆破, 枚举所有的4字符组合 去计算crc32校验码, 查看是否和压缩包中的 crc 值相等.
```

![[Pasted image 20261102115452.png]]

```
得到了一堆base64, 转成 16进制.
发现缺少压缩包头, 我们对其进行拼接 52 61 72 21 1A 07 00
```

![[Pasted image 20261102115713.png]]

```
注意到一个小纰漏, 将 7A 改为 74, 得到flag
```

![[Pasted image 20261102115749.png]]

![[Pasted image 20261102115851.png]]\



题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=a3726a74-3fe0-48f6-966c-ffe065e65596)
[GXYCTF2019]gakki
```

```
得到一个图片, 检查信息, 发现一个rar, 但是需要密码, john爆破得到4位数字密码.
得到了一个大堆乱码, 想到了统计数字的次序加密, 写个脚本
```

![[Pasted image 20261102121442.png]]

![[Pasted image 20261102121451.png]]

![[Pasted image 20261102121500.png]]

```
GXY{gaki_IsMyw1fe}DAQOWJHNSEKUP*Z&8#294BC%^V$3@)(R-FT05=L76ohqdujlmczxnpbvtr![;,. '
```




题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=446dc2eb-f186-415b-9659-8d4f8fbbf6a6)
[ACTF新生赛2020]明文攻击
```

```
解压得到了一个图片, 检查发现里面有一个zip, 但是倒不出来.
用010查看, 发现16进制编码, 将其另存到1.zip
```

![[Pasted image 20261102130704.png]]

```
发现缺失zip头部编码, 将其补齐即可
```

![[Pasted image 20261102130739.png]]

```
也要得到了 flag.txt
```

![[Pasted image 20261102130807.png]]

```
根据题解知道了 检查文件的 crc码, 发现假flag.txt 和 真flag.txt使用的是同一种加密方式.
使用 7z
7z l -slt <zip文件> | grep -E '^(Path|CRC)'
```

```bash
┌──(root㉿kali)-[/home/…/2026_ctf/CTF2/MISC/[ACTF新生赛2020]明文攻击]
└─# 7z l -slt 1.zip | grep -E '^(Path|CRC)'
Path = 1.zip
Path = flag.txt
CRC = B0C530D8
                                                                                                                                                                                 
┌──(root㉿kali)-[/home/…/2026_ctf/CTF2/MISC/[ACTF新生赛2020]明文攻击]
└─# 7z l -slt res.zip | grep -E '^(Path|CRC)'
Path = res.zip
Path = flag.txt
CRC = B0C530D8
Path = secret.txt
CRC = 483344C3
```

```
发现他们的crc码是一样的, 那我们可以用 1.zip来爆破 res.zip的, 也就是 crc爆破.
但是这里看了一圈都是用的wp, 写脚本太麻烦, 工具应该也不能用, 所以一笔带过.
得到flag

flag{3te9_nbb_ahh8}
```

![[Pasted image 20261102135516.png]]




题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=91fe0293-3627-41e0-b4ec-d4925af7cbf9)
[BSidesSF2019]zippy
```

```
简单的流量题. 查看协议发现全是tcp文件传输协议, 以及data.
binwalk 得到zip
在数据包中找到密码
得到flag
```

![[Pasted image 20261102140348.png]]

![[Pasted image 20261102140340.png]]

![[Pasted image 20261102140407.png]]





题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dall&challenge=586d79f3-ff1a-45b5-a61f-4f320b7fe4e6)
[NewStarCTF 公开赛赛道]最后的流量分析
```

```
注意到有很多的200包, 且包中的
Line-based text data: text/html (15 lines)
包含 信息
```

![[Pasted image 20261102180850.png]]

```
发现最后几个包中含有信息
```

![[Pasted image 20261102180922.png]]

```
<h2>好耶！你有这条来自f1ag_is_here条留言</h2>    </div>\r\n
那么我们用 http.file_data contains "f1ag"
得到了多个数据, 并且注意到 
```

![[Pasted image 20261102181538.png]]

![[Pasted image 20261102181548.png]]

![[Pasted image 20261102181558.png]]

```
逐个查看发现里面有fla....
那么flag 为:
flag{c84bb04a-8663-4ee2-9449-349f1ee83e11}
```





题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dall&challenge=11ef9853-104a-4ee0-bcb4-501666aeb6a7)
key不在这里
```

```
扫描得到了, 我们需要注意到
10210897103375566531005253102975053545155505050521025256555254995410298561015151985150375568
这个需要转换成ascii码.
```

![[Pasted image 20261102195503.png]]

![[Pasted image 20261102195440.png]]

```
得到 flag
```





题目

```
[湖南省赛2019]Findme
```

```
发现有很多的 http 登录包, 那我们直接检查login 发现里面后 账号和密码, 但是密码全是乱码, 
但是还有很多, 我们想到了他后可能最后几个就是完整密码, 倒着找, 得到了完整密码.
得到 flag
```

![[Pasted image 20261103174954.png]]

![[Pasted image 20261103174735.png]]




题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dmy&challenge=7a57eafa-4a09-4699-9163-7766ba6c2a8f)
[XMAN2018排位赛]通行证
```

![[Pasted image 20261103175251.png]]


```
得到了乱码, 注意到了里面有 {} 那这是不是栅栏加密,
我们不妨, 手写或者写个脚本.
```

![[Pasted image 20261103180327.png]]

```
发现什么都没得到, 那么用在线网站
kzna{blnl_abj_lbh_trg_vg} key = 7

但是得到密码发现还是不行, 查看题解得知还需要再次移位, 写个脚本
```

![[Pasted image 20261103181327.png]]

![[Pasted image 20261103181401.png]]

```
得到了一堆, 但是都不行, 用在线网站
```

![[Pasted image 20261103181753.png]]

```
得到flag
```




题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dall&challenge=d5bdfd61-36ed-489b-bc8d-67b6ec12cf6b)
[湖南省赛2019]Findme
```

```
得到了 5 张图.
其中第一张打不开.
```

![[Pasted image 20261103182712.png]]

```
找了一圈啥也没找到, 看题解得知要写脚本爆破, p1的行和宽
```

![[Pasted image 20261103184648.png]]

![[Pasted image 20261103184714.png]]

```
用脚本爆破后得到了图片, 但是不全, 再用010打开发现里面的变量被修改.
怎么判断呢, 我们打开一个干净的png看一下变量对比.
```

![[Pasted image 20261103184804.png]]

```
所以, 
49 44 41 54

```

![[Pasted image 20261103185615.png]]

```
正常的
```

![[Pasted image 20261103185633.png]]

```
不正常的,选中正常的之后, 我们将 IDAT 的编码 记录并替换掉错误地方的编码.
然后在不同通道内, 找到了二维码.
```

![[Pasted image 20261103185827.png]]

```
得到 ZmxhZ3s0X3

我们继续查看 p2, 发现里面有 7z, 我们将其保存为7z, 发现不行, 没思路看题解得知, 

好像是这个7z的文件头编码不全, 我们需要补全, 但是在 压缩包中文件头编码最短的就是 zip, 也就是 PK..
所以我们直接替换成这个, 就行得到zip压缩包, 就可以正常解压.

当然如果你记得其他的文件头编码, 那么想修改为什么类型的要所报.

但是不知道为什么 改成 PK.. 可以到后面再试 PK 却不行, 会报错.
```

![[Pasted image 20261103192938.png]]

```
改成PK, 解压得到了很多文件, 
```

![[Pasted image 20261103193025.png]]

```
在最大的文件里面找到了
1RVcmVfc

在 P3 中查看 变量找到了 隐藏的16进制编码.

将每个的收集起来

33526C5A33303D
```

![[Pasted image 20261103193733.png]]

![[Pasted image 20261103193814.png]]

![[Pasted image 20261103194334.png]]

```
得到了 P3 的
3RlZ30=
或者写个脚本

看 P4, 在末尾得到
cExlX1BsY=
```

![[Pasted image 20261103194419.png]]

```
P5 也是在屁股

Yzcllfc0lN
```

![[Pasted image 20261103194743.png]]

```
接下来就是超极拼装了, 已知=是尾巴, 那么p3 或者 p4 就是最后的了.

但是我发现题解的p4没加=, 说明这个=是错误的, 那么我们只要p3为最后即可.

写个脚本吧
```

![[Pasted image 20261103200250.png]]

```
得到flag
```





题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dall&challenge=db706b0f-4042-461c-8395-d2af3decba32)
[UTCTF2020]docx
```

```
检查文件发现是PK头, 将其格式修改为 zip, 解压得到文件
```

![[Pasted image 20261104085312.png]]

```
在图片中找到了 flag
```

![[Pasted image 20261104085428.png]]



题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dall&challenge=64c1b64e-9bcf-41eb-9be1-ec381bf2fec5)
[DDCTF2018](╯°□°）╯︵ ┻━┻
```

![[Pasted image 20261104085824.png]]

```
得到文件, 尝试解码 from hex 发现全是乱码.
没思路看题解得知, 我们需要将其转为10进制后, 再计算是否在可打印字符的范围内, 如果不在, 我们需要将这些字符的ascii码值转为 127 内.
```

![[Pasted image 20261104090816.png]]

![[Pasted image 20261104090832.png]]




题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dall&challenge=be72a414-f1c3-4667-abbb-66fc32fc61d8)
[NewStarCTF 2023 公开赛道]机密图片
```

![[Pasted image 20261104093036.png]]

```
得到了文件后发现是一个图片, 扫码得到了信息但是没用,
检查了一下隐藏文件, 但是没有找到.
尝试用脚本爆破行和宽但是, 还是原来的行和宽.

```

![[Pasted image 20261104093004.png]]

```
奥, 想起来, 还没有检查文件信息, 在他的通道里面找到了flag
```

![[Pasted image 20261104093251.png]]







题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dall&challenge=6199b78a-efe0-4e59-b177-b15e9c6eb0f6)
[ACTF新生赛2020]music
```

```
是一个m4a格式的文件, 但是这个文件打不开, 用 010 打开发现什么都没有, 检查也什么都没有.
没有思路, 看题解得知, 
在 010 中注意到有很多的 A1 说明 是被异或后的, 我们需要异或一次.

```

![[Pasted image 20261105101415.png]]

![[Pasted image 20261105101436.png]]

```
得到了正常的音频文件.
actfabcdfghijk
需要抛去前面的 actf 得到了 abcdfghijk .
```




题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dall&challenge=3cf21c35-873a-4a27-9741-2732358230ff)
[SUCTF 2019]Game
```

```
得到一个网站和一个图片
先看网站, 进入 index.html 发现这个静态网站一直在刷新, 我们禁用一手js, 不再刷新.
得到了网站的源码, 查看得到了flag
```

![[Pasted image 20261105102715.png]]

```
ON2WG5DGPNUECSDBNBQV6RTBNMZV6RRRMFTX2===
base32解码得到
suctf{hAHaha_Fak3_F1ag}

但是不对, 我们继续找, 没有再找到有用信息, 查看图片, 得到了密文.
U2FsdGVkX1+zHjSBeYPtWQVSwXzcVFZLu6Qm0To/KeuHg8vKAxFrVQ==

看着像base64, 但是不是, 尝试了多个方法, 没思路.
查看题解得知,
这个加密是 DES加密吗, 因为这个密文的头部是 U2FsdGVkX1,
但是有需要密钥, 而密钥又是那个假flag, 
```

![[Pasted image 20261105102850.png]]

```
用不了 cyberchef 的原因是因为, 只有 DES 而没有 3DES, 所以没有办法解密.

用在线网站
[在线Triple DES加密 | Triple DES解密- 在线工具](https://www.sojson.com/encrypt_triple_des.html)
得到 flag
```

![[Pasted image 20261105103559.png]]




题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dall&challenge=cd3f6909-dcd5-4018-9a97-b08cd71844d2)
[安洵杯 2019]吹着贝斯扫二维码
```

```
解压得到一堆3~4kb的小文件, 还有一个flag.zip, 但是要密码.
我们先看一个 文件类型 JFIF, 是一个图片,
写个脚本, 给这些无后缀的文件都加上脚本.
```

![[Pasted image 20261105104040.png]]

```
然后将这些图片进行拼接, 得到了二维码.
```

![[Pasted image 20261105161458.png]]

![[Pasted image 20261105161445.png]]

![[Pasted image 20261105161552.png]]

```
扫码得到了
BASE Family Bucket ??? 
85->64->85->13->16->32
不对, 这个好像是加密步骤, 我们正着倒着都试一下.

但是我们没有找到密文, 查看题解得知要在压缩包中找到他的备注信息.
```

![[Pasted image 20261105161658.png]]

```
得到密文,
GNATOMJVIQZUKNJXGRCTGNRTGI3EMNZTGNBTKRJWGI2UIMRRGNBDEQZWGI3DKMSFGNCDMRJTII3TMNBQGM4TERRTGEZTOMRXGQYDGOBWGI2DCNBY
然后按照解密步骤解密.
发现里面有一个13, 但是好像没有 base13, 最常见的13就是 rot13, 
发现cyberchef里面没有 base16, 那我们用 py 手写一下.
```

![[Pasted image 20261105162726.png]]

![[Pasted image 20261105162741.png]]

```
得到压缩包密码,
ThisIsSecret!233
解压得到 flag
flag{Qr_Is_MeAn1nGfuL}
```




```
BUUCTF：[UTCTF2020]spectogram
打开音频, 右击设置 频谱图
得到 Flag
```

![[Pasted image 20261111174512.png]]

![[Pasted image 20261111174437.png]]




```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dall&challenge=a5d6592c-c246-4e06-9ec3-330abd42342a)
[watevrCTF 2019]Evil Cuteness

检查发现没有什么东西, 在 010 中的末尾找到了 PK, 那我们就提取出来, 并另存为 .zip, 解压得到flag

watevr{7h475_4c7u4lly_r34lly_cu73_7h0u6h}
```

![[Pasted image 20261111175259.png]]

![[Pasted image 20261111175404.png]]

![[Pasted image 20261111175418.png]]




```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dall&challenge=1c727f79-ad7b-419f-8e39-7b2a12018a95)
[SCTF2019]电单车

通过分析音频得知, 这个编码,
0 0111010010101010011000100 011101001010101001100010

查看题解得知 这是钥匙信号

同步引导码 8 bit   +   地址位 20 bit   +   数据位 4 bit   +    停止码 1 bit

0       01110100101010100110   0010     0
同步码         地址位          数据位  停止码

flag 就是地址位
flag{01110100101010100110}
```

![[Pasted image 20261111183729.png]]




```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dall&challenge=10774a1e-e6d0-4053-a236-805f0c0f9193)
[MRCTF2020]Unravel!!

得到一个 JM.png 和 一个 Look... 的 音频文件, 检查了发现这里面什么都没有, 
除了 最后的 这个 有一个 key=U2FsdGVkX1/nSQN+hoHL8OwV9iJB/mSdKk5dmusulz4=

用 base64 解码得到了乱码, 不过开头却是 Salted__

这说明是用 AES 加密的, 我们现在还需要一个 key

检查图片得到了文件 , 其中有图片 Tokyo, 这个key

AES解码 得到了 CCGandGulu, 这个是压缩包密码

然后得到了一个音频文件, 我们用 Audacity 没有检查到任何东西, 用沉默之眼得到了 flag

MRCTF{Th1s_is_the_3nd1n9}
```

![[Pasted image 20261111193127.png]]

![[Pasted image 20261111193347.png]]

![[Pasted image 20261111193421.png]]

![[Pasted image 20261111193846.png]]

![[Pasted image 20261111193010.png]]

![[Pasted image 20261111193015.png]]





```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dall&challenge=f0f03628-de72-42c9-9f41-077c7a095b5d)
[MRCTF2020]千层套路

得到一个压缩包, 发现有备注, 
尝试了一下它的名字发现这些名字就是压缩包密码.

手动解压缩发现太慢了, 写个脚本. 得到了 一堆坐标, 我们需要用 py 渲染出来, 再写个脚本.

扫码得到 flag
MRCTF{ta01uyout1nreet1n0usandtimes}
```

![[Pasted image 20261111194306.png]]

![[Pasted image 20261111201655.png]]

![[Pasted image 20261111202055.png]]

![[Pasted image 20261111202227.png]]




题目

```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dall&challenge=0df867b6-5b64-4f45-8173-3606f7321748)
一路到底

得到了一堆文件, 其中这些文件的内容是说打开 "xxx" 名字的文件,
尝试逃课, 直接 搜 flag, 发现不行.

看了一下题解: 发现人家的思路是, 发现每个文本头部都有一串数字, 转成 16 进制发现是zip的压缩头, 那么我们就需要收集这些 编码, 来写成 zip.

写个脚本, 得到了 压缩包, 需要爆破, 得到密码 tgb678
这个爆破直接用的别人的 wp, 因为这个密码爆破工具比赛的时候应该用不了.

解压得到 图片, 这个图片的文件头有问题, 我们需要改成 jpg 的文件头, 
也就是 FF D8 FF E0, 得到 flag

flag{0c6b489ca956e2fd94dce12be4bf0729}
```

![[Pasted image 20261112083122.png]]

![[Pasted image 20261112092124.png]]

![[Pasted image 20261112093108.png]]

![[Pasted image 20261112093141.png]]





```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dall&challenge=1ff3e044-c4f9-4b57-ab1c-9da192a9e7fa)
[NewStarCTF 公开赛赛道]Whats HTTP

发现里面一堆尝试登录, 并且只用 http 的 包, 先检索 flag 发现他一直在爆破目录, 失败了,
那我们看成功的 包
http.response.code == 200
得到 成功的 包, 得到 flag 编码, 解码得到 flag
from base64 -> from hex

flag{4f33649d030c6778426971b54dd72ece}
```

![[Pasted image 20261112181200.png]]

![[Pasted image 20261112181224.png]]

![[Pasted image 20261112181303.png]]

![[Pasted image 20261112180742.png]]



```
[CTF²](https://ctf2.dasctf.com/dashboard/practice/b9bbb32f-f186-458f-b90b-12440c0f6aea?tab=challenges&solved=false&returnTo=%2Fdashboard%2Fpractice%3Fview%3Dall&challenge=a8873400-0460-41db-90ca-823d9818ecd4)
[WUSTCTF2020]spaceclub

发现里面 是 二进制, 写个脚本,
得到flag

wctf2020{h3re_1s_y0ur_fl@g_s1x_s1x_s1x}
```

![[Pasted image 20261112182521.png]]

![[Pasted image 20261112182406.png]]





题目

```
[ctf.show](https://ctf.show/challenges#%E6%B2%A1%E8%80%B3%E6%9C%B5%E9%83%BD%E5%8F%AF%E4%BB%A5-4479)

## 没耳朵都可以

先自己看了一下音频, 我看到这个没有耳朵也可以 还以为是那种 音频隐写之类的, 但是什么都没有, 检查文件 什么没有, 检查16进制编码, 什么也没有.

查看题解得知, 需要将 

在每个标志位中有二进制, 我们需要逐个提取出来, 写个脚本.
得到二进制后, 我需要手动缩放2进制找flag, 这里我用的脚本, 看的题解.

得到flag
```

![[Pasted image 20261116110101.png]]

![[Pasted image 20261116112318.png]]




```
[ctf.show](https://ctf.show/challenges#Base64%E5%A4%9A%E5%B1%82%E5%B5%8C%E5%A5%97%E8%A7%A3%E7%A0%81-4564)
## Base64多层嵌套解码
### 100
这道题有点意思,我们需要按照加密逻辑进行解码
btoa(x) 把 x 转换成 bae64
.slice(3)/.substr(2) 截断开头几个字符(从 蒂 2 位取到结尾)
.resverse()翻转

反推有点难, 不过是推出来了, 并且得到了500多个结果, 又看了题解得知, 
他们显示对原密文进行的逆行, 得到了原 flag, 
感觉都差不多, 不过我的方法更轻松一点.

CTF{base64_brute_force_success}
```

```js
document.getElementById('loginForm').addEventListener('submit', function(e) {
const correctPassword = "SXpVRlF4TTFVelJtdFNSazB3VTJ4U1UwNXFSWGRVVlZrOWNWYzU=";
let encoded = btoa(input);                          

encoded = btoa(encoded + 'xH7jK').slice(3);        

encoded = btoa(encoded.split('').reverse().join('')); 

encoded = btoa('aB3' + encoded + 'qW9').substr(2); 

return btoa(encoded) === correctPassword;          
```

![[Pasted image 20261116100324.png]]




题目

```
[ctf.show](https://ctf.show/challenges#HTTPS%E4%B8%AD%E9%97%B4%E4%BA%BA%E6%94%BB%E5%87%BB-4565)

给了我们一个 日志和 一个流量包

查看题解得知, 我们需要将 这个 sslkey.log 一般是 ssl/tls 密钥, 我们需要将放置到 wireshark 中

感觉之前做过这个类似的题, 只是密钥的类型不一样, 

编辑 -> 首选项 -> Protocols -> TLS -> pre-Share Key

然后得到了隐藏的流量包, 得到flag

CTF{https_secret_data}
```


![[Pasted image 20261116102746.png]]

![[Pasted image 20261116102807.png]]

![[Pasted image 20261116102922.png]]





















