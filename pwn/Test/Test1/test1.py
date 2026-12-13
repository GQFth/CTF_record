from capstone import *
from pwn import *
context(arch = 'amd64')


s = """
C5 D8 19 75 D8 13 7C A0  D8 19 DD 80 D8 19 C5 88
DC 19 D5 B0 57 D5 68 90  90 90 90 7B DB 1B DD 68
2A 3B 3A 3A BA 19 58 67  7A 19 58 51 68 8F B9 52
19 40 91 50 91 40 91 50  B9 51 19 5A D8 F3 42 D8
1B D5 88 D8 91 40 9F 26  80 1B D5 68 D8 F3 58 D8
1B D5 80 D8 91 58 9F 26  90 A1 52 1B D5 68 D8 08
18 C4 95 40 13 D5 68 91  13 ED 68 88 EE 3F 57 D5
6C 90 90 90 90 7B A2 1B  D5 6C D8 08 9F 26 D4 95
40 9F 2E 40 1B D5 6C D8  08 D8 1D 9C 15 90 90 90
90 D8 1B D5 B0 D8 91 58  1B 90 A9 52 E4 97 28 90
90 90 90 7B 9F 13 D5 6C  91 13 ED 6C 88 EE 58 28
91 90 90 90 D8 13 54 A0  CD 53 00 00 00 00 00 00
"""

key = "114514"

'''
s = s.strip().split()
for i in range(len(s)):
    s[i] = 0x90 ^ int(s[i], 16)
    print(chr(s[i]), end = '')

print(s)
'''

s = s.strip().split()

shellcode = bytes([int(b, 16) ^ 0x90 for b in s])

md = Cs(CS_ARCH_X86, CS_MODE_64)
print(f"{'地址':<10} | {'机器码':<20} | 汇编指令")
print("-" * 50)

for i in md.disasm(shellcode, 0x404060):
    code_hex = shellcode[i.address - 0x404060 : i.address - 0x404060 + i.size].hex()
    print(f"0x{i.address:x} | {code_hex:<20} | {i.mnemonic} {i.op_str}")

'''
# s = "C5 D8 19 75 D8 13 7C A0  D8 19 DD 80 D8 19 C5 88"
decode_ = [int(b, 16) ^ 0x90 for b in s]
print(bytes(decode_).hex())
'''

'''
for i in range(26):
    char_ = int(s[i], 16) ^ ord(key[i % 6])
    print(char_, end = '')
'''    

payload = b'a' * 25
