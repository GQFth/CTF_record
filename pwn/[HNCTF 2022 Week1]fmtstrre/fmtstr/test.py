from pwn import *

s = "0x7f84da613643.0x7f84da614790.0x7f84da614790.(nil).(nil).0x2e70252e41414141.0x70252e70252e7025.0x252e70252e70252e.0x2e70252e70252e70.0x70252e70252e7025.0x7f840a70252e.0x2.0x7ffe59b5f738"
nums = list(s.split('.'))

for i in range(len(nums)):
    if nums[i] == "(nil)":
        print("(nil)\n")
        continue
    ans = int(nums[i], 16)
    print(p64(ans), '\n')