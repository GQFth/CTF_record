'''
2026/11/7 13点56分 deepseek 编写
'''

# sub_401000 是"常量混淆函数"——用几条花指令藏一个常数，手算即可，不需要动态调试
# 反汇编（EXE .text 段 0x401000）：
#   00401000  55               push ebp
#   00401001  8B EC            mov  ebp, esp
#   00401003  B8 57 00 07 80   mov  eax, 80070057h
#   00401008  8B D0            mov  edx, eax          <-- 关键：edx 被赋成和 eax 一样
#   0040100A  66 33 C2         xor  ax, dx            <-- 于是 ax ^ dx 恒等于 0
#   0040100D  C1 C0 04         rol  eax, 4
#   00401010  66 D1 E8         shr  ax, 1
#   00401013  5D               pop  ebp
#   00401014  C3               ret

eax = 0x80070057
edx = eax

ax = (eax & 0xFFFF) ^ (edx & 0xFFFF)        # xor ax, dx
eax = (eax & 0xFFFF0000) | ax               # 高 16 位保留
print("xor 之后 : %08X" % eax)

eax = ((eax << 4) | (eax >> 28)) & 0xFFFFFFFF   # rol eax, 4
print("rol 之后 : %08X" % eax)

ax = (eax & 0xFFFF) >> 1                    # shr ax, 1
eax = (eax & 0xFFFF0000) | ax
print("shr 之后 : %08X  ->  低字节 = %02X (%d)" % (eax, eax & 0xFF, eax & 0xFF))

key = eax & 0xFF
print("key =", key)

# ---- 主函数逻辑（IDA 伪代码）----
#   v1 = strlen(input);
#   v4 = sub_401000();                 // = 4
#   for (i = v1-1; i >= 0; --i) {
#       out[i] = v4 ^ input[i];
#       v4 = input[i];
#   }
#   把 out 与 byte_403000 的 39 字节逐字节比较
#
# 倒推：
#   out[38] = key    ^ input[38]      -> input[38] = out[38] ^ key
#   out[i]  = input[i+1] ^ input[i]   -> input[i]  = out[i] ^ input[i+1]
# 所以把 input[39] 当作 key，从后往前滚。

t = bytes([0x0D, 0x26, 0x49, 0x45, 0x2A, 0x17, 0x78, 0x44, 0x2B, 0x6C, 0x5D, 0x5E, 0x45, 0x12, 0x2F, 0x17,
           0x2B, 0x44, 0x6F, 0x6E, 0x56, 0x09, 0x5F, 0x45, 0x47, 0x73, 0x26, 0x0A, 0x0D, 0x13, 0x17, 0x48,
           0x42, 0x01, 0x40, 0x4D, 0x0C, 0x02, 0x69])

s = [0] * 39
prev = key
for i in range(38, -1, -1):
    s[i] = t[i] ^ prev
    prev = s[i]

flag = bytes(s).decode()
print("flag =", flag)
