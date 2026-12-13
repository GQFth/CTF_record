import base64
nums = "CE DC C5 D2 C0 FD F1 E3  EA E5 E9 EB E3 D9 F2 E9 D9 F2 EE E3 D9 CA EF E8 F3  FE D9 F1 E9 F4 EA E2 A7 FB"
nums = list(map(lambda x: int(x, 16), nums.split()))
for num in nums:
    print(chr(num ^ 0x86), end = "")
