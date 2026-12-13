from pwn import *
context(log_level = 'debug')
file_ = r"E:\ctf\CTF2\REVERSE\reverse3\reverse_3.exe"
q = process(file_)

Str2 = "e3nifIH9b_C@n@dH"
b64 = ''.join(chr(ord(Str2[i]) - i) for i in range(len(Str2)))
flag = base64.b64decode(b64).decode()

q.sendline(flag)
q.recvline()