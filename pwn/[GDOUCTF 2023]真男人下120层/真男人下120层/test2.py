from pwn import *

context(arch = 'amd64', os = 'linux', log_level = 'debug')

p = remote('node4.anna.nssctf.cn', '27043')
io = process(r'D:\vs2022\vs2022的项目文件\Project\26_test4.c')

rand_list = []
for i in range(120):
    c = io.recv(1).decode('ascii')
    rand_list.append(c)

io.close()

for i, c in enumerate(rand_list):
    p.sendline(c)
p.interactive()