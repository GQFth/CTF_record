from pwn import *
context(os = 'linux', log_level = 'debug')
p = remote("745f2d029d3724831fa451b3.tcp-ctf2.dasctf.com", 9999, ssl=True, sni="745f2d029d3724831fa451b3.tcp-ctf2.dasctf.com")
p.interactive()