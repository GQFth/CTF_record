import pickle

# 先将文件读取出来
f = open(r"E:\ctf\CTF2\MISC\我爱Linux\1.txt", 'rb+')

# 还需要一个写入文件
fw = open(r"E:\ctf\CTF2\MISC\我爱Linux\1_w.txt", 'w')

# 反序列化文件编译, 并转码
a = pickle.load(f)
pickle = str(a)
# 保存到 fw
fw.write(pickle)

f.close()
fw.close()