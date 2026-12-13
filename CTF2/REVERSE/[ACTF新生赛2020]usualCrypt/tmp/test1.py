import base64
import string
s = "ZmxhZ3tiGNXlXjHfaDTzN2FfK3LycRTpc2L9"
# s = "zMXHz3TIgnxLxJhFAdtZn2fFk3lYCrtPC2l9"
new_dict = "ABCDEFPQRSTUVWXGHIJKLMNOYZabcdefghijklmnopqrstuvwxyz0123456789+/"
old_dict = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"

res = base64.b64decode(ans := s.translate(str.maketrans(new_dict, old_dict)))

ans += '=' * (len(ans) % 4)
print(ans)
print(base64.b64decode(ans))
print(res)