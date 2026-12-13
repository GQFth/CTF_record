from pwn import *

s = "66 0A  6B 0C 77 26 4F 2E 40 11 78 0D 5A 3B 55 11 70 19 46 1F 76 22 4D 23 44 0E 67 06 68 0F 47 32 4F 00".split()
nums = []
for c in s:
    nums.append(int(c, 16))
print(nums)

x = [0] * 33
x[0] = nums[0]
for i in range(1, 33):
    x[i] ^= nums[i] ^ nums[i - 1]

print(''.join(chr(c) for c in x))