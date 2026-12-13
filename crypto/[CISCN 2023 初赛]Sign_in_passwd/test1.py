import base64
import string
from Crypto.Util.number import *
from urllib.parse import *
s = "j2rXjx8yjd=YRZWyTIuwRdbyQdbqR3R9iZmsScutj2iqj3/tidj1jd=D"
ans = "GHI3KLMNJOPQRSTUb%3DcdefghijklmnopWXYZ%2F12%2B406789VaqrstuvwxyzABCDEF"
# url解码
ans = unquote(ans)
print("ans = ", ans)
print(len(ans))
ascii_base64 = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
# 建立映射关系
a = str.maketrans(ans, ascii_base64)
# 执行替换
b = s.translate(a)
# base64解码
c = base64.b64decode(b)
print(c)