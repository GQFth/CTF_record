from pwn import *
context(log_level = 'debug')

q = remote("node5.anna.nssctf.cn", "29956")

q.recvline("OHHH!,give you a gift!\n")
