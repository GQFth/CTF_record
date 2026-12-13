from pwn import *
context(log_level = 'debug')
file_ = r"E:\ctf\CTF2\REVERSE\reverse1\reverse_1.exe"
q = process(file_)

# .data:000000014001C000 Str2            db '{hello_world}',0    ; DATA XREF: main_0+4B↑o
print(chr(111))

for c in "{hello_world}":
    if ord(c) == 111:
        print(chr(48), end = '')
    else:
        print(c, end = '')
# {hell0_w0rld}

payload = b'{hell0_w0rld}'
q.sendline(payload)
q.recvline()