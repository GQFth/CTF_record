import base64

# 更改为自己的base.txt文件路径
my_file = r'E:\ctf\reverse\[安洵杯 2019]JustBase\justaBase\base.txt'

try:
    with open(my_file, 'r') as file:
        my_str = file.read()
        print('文件读取成功，内容为', my_str)
except FileNotFoundError:
    print(f"文件 '{my_file}' 未找到")
except Exception as e:
    print(f"读取文件时出错：{e}")

my_dict = {'!': '1', '@': '2', '#': '3', '$': '4', '%': '5', '^': '6', '&': '7', '*': '8', '(': '9', ')': '0'}
flag_str = ''

for i in my_str:
    if i in my_dict:
        flag_str += my_dict[i]
    else:
        flag_str += i
print("特殊符号替换后字符串为%s" % flag_str)
print("base64解码后字符串为%s" % base64.b64decode(flag_str).decode())
