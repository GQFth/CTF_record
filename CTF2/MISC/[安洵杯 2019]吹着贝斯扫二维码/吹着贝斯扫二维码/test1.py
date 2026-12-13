# coding=utf-8
# python3

import os
from PIL import Image

# 锁定到脚本所在目录，避免 cd 失败导致操作错目录
os.chdir(os.path.dirname(os.path.abspath(__file__)))
print('工作目录:', os.getcwd())

# 图片压缩后的大小
width_i = 134
height_i = 130

# 每行每列显示图片数量
row_max = 6
line_max = 6

all_path = []
num = 0
pic_max = line_max * row_max

# 获取文件夹下 .jpg 文件名列表
dir_list = [f for f in os.listdir('.') if f.endswith('.jpg')]
print('找到 jpg 文件数:', len(dir_list))

# 将文件列表重新排序（按文件原始数据末尾的数字）
# 原逻辑：从 36 倒序到 1，每次找到匹配的插到 all_path 最前面 → 最终 1~36 正序
for i in range(36, 0, -1):
    for file in dir_list:
        if file in all_path:          # 已选过就跳过，避免重复
            continue
        with open(file, 'rb') as f:
            n1 = f.read()
        n2 = n1[-2:]                  # 最后 2 字节

        if i > 9:
            # 两位数：最后 2 字节里包含这个数字的字符串（如 b'12'）
            if str(i).encode() in n2:
                all_path.insert(0, file)
                break
        else:
            # 一位数：原脚本用 n1.encode('hex')[-4:] 判断倒数第 3 字节是否为 0xd9
            # Python 3 用 n1.hex()[-4:]
            if 'd9' in n1.hex()[-4:] and str(i).encode() in n2:
                all_path.insert(0, file)
                break

print('排序后文件数:', len(all_path))
print(all_path)

# 创建画布
toImage = Image.new('RGBA', (width_i * line_max, height_i * row_max))

# 拼接图片
for i in range(row_max):
    for j in range(line_max):
        if num >= len(all_path):
            break
        pic_fole_head = Image.open(all_path[num])
        wihth, height = pic_fole_head.size
        tmppic = pic_fole_head.resize((width_i, height_i))
        loc = (int(j % line_max * width_i), int(i % line_max * height_i))
        print(loc, all_path[num])
        toImage.paste(tmppic, loc)
        num += 1
    if num >= pic_max:
        break

toImage.save('merged.png')
print('已保存 merged.png')