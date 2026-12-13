
![[Pasted image 20260922162056.png]]

binwalk <文件名>


![[Pasted image 20260922162312.png]]有一个txt文件

这里有两种方法

	一、binwalk -e <文件名>

![[Pasted image 20260922164005.png]]

	得到了
	QR_code文件夹![[夸克.lnk]]

	二、formost <文件名>
	
	得到out文件夹
	

那么得到文件夹后
我们需要带有密码的zip


使用
fcrackzip -b -c 1 -l 1-4 -u <文件>
	
	-b 暴力破解
	-c 1 指定字符集
	-l 1-4 密码长度 1 到 4
	-u 验证密码


![[Pasted image 20260922164540.png]]

得到flag

