from Crypto.Util.number import *
import gmpy2

s = "ABAABBBAABABAABBABABAABBABAAAABBABABABAAABAAABBAABBBBABBABBABBABABABAABBAABBABAAABBAABBBABABABAAAABBAAABABAABABBABBBABBAAABBBAABABAABBAAAABBBAAAABAABBBAABBABABAABABAAAAABBBBABAABBBBAAAABBBBBAB"

ans = s.replace('A', '0').replace('B', '1')
num = int(ans, 2)

# 计算需要多少字节来表示这个数字
byte_length = (num.bit_length() + 7) // 8
# 使用 to_bytes 方法 来指定长度 和 字节序
res = num.to_bytes(byte_length).decode()
print(res)