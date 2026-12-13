with open("", 'r') as f:
    data_ = f.read()
dec = ""
for i in range(data_):
    tmp = int(i, 16) ^ 5
    dec += hex(tmp)[2:]

# 将得到的文件数据写入到 新的文件中, 也可也不写输出后直接查找
f2 = open("", 'wb')
f2.write(dec.decode('hex'))
f2.close()