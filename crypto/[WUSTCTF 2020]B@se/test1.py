import base64
import hashlib
import itertools
import binascii

dict_s = "ABCDEFGHIGKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"

s = "MyLkTaP3FaA7KOWjTmKkVjWjVzKjdeNvTnAjoH9iZOIvTeHbvD=="
s2 = "JASGBWcQPRXEFLbCDIlmnHUVKTYZdMovwipatNOefghq56rs****kxyz012789+/"

s3 = "JASGBWcQPRXEFLbCDIlmnHUVKTYZdMovwipatNOefghq56rskxyz012789+/"

s_set = set(s3)
dict_s_set = set(dict_s)

miss_dict = dict_s_set - s_set

print(f'缺失 = {sorted(miss_dict)}')
#  ['3', '4', 'j', 'u']


# ans = base64.b64decode(s)
# print(ans)

# cipher = "MyLkTaP3FaA7KOWjTmKkVjWjVzKjdeNvTnAjoH9iZOIvTeHbvD=="
# sorted_miss_dict = sorted(miss_dict)

# for i in itertools.permutations(sorted_miss_dict, 4):
#     k = "JASGBWcQPRXEFLbCDIlmnHUVKTYZdMovwipatNOefghq56rs" + "".join(i) + "kxyz012789+/"
#     a = ""
#     for j in cipher:
#         if j == '=': continue
#         a += bin(k.index(j))[2:].zfill(6)
    
#     hex_s = hex(int(a, 2))[2:]
#     if len(hex_s) % 2:
#         hex_s = '0' + hex_s
#     data = binascii.a2b_hex(hex_s)
#     decoded = data.decode()
#     if 'flag' in decoded.lower() or 'ctf' in decoded.lower():
#         print(decoded)
    


import binascii
import itertools
cipher = 'MyLkTaP3FaA7KOWjTmKkVjWjVzKjdeNvTnAjoH9iZOIvTeHbvD' # 全排列组合
s = ['j','u','3','4']
for i in itertools.permutations(s,4): # 4就是把s列表里的字母4个为一组排列
    k = "JASGBWcQPRXEFLbCDIlmnHUVKTYZdMovwipatNOefghq56rs"+ "".join(i) + "kxyz012789+/"  # "".join(i)排列的结果（join() 方法用于将序列中的元素以指定的字符连接生成一个新的字符串）
    a = ""
    for j in cipher:
        a += bin(k.index(j))[2:].zfill(6)
    print(binascii.a2b_hex(hex(eval("0b"+a))[2:-1]))