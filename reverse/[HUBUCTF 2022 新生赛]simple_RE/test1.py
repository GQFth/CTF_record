import base64
import string

s1 = "5Mc58bPHLiAx7J8ocJIlaVUxaJvMcoYMaoPMaOfg15c475tscHfM/8=="

b64_dict = "qvEJAfHmUYjBac+u8Ph5n9Od17FrICL/X0gVtM4Qk6T2z3wNSsyoebilxWKGZpRD"
usully_dict = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"

# translate 字符替换函数
# 先用 translate() 建立映射关系, 再用 .translate 进行替换
# 就是将s1 的东西都根据 自定义的映射表替换成 原字符
# b64.decode(密文.translate())
print(base64.b64decode(
    s1.translate(
        str.maketrans(b64_dict, usully_dict)
        )
    ).decode())