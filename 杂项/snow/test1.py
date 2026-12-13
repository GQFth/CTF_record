import re, os

file_ = r"E:\ctf\杂项\snow\misc.jpg"

time_ = int(os.path.getmtime(file_) * 10 ** 9)
print(time_)
time_ = str(int(time_ * 2 ** 64 - 1) / 10 ** 9)

ans = re.findall(r'1[0-2][0-9] | [4-9][0-9] | 3[2-9]', time_)
print(bytes(ans).decode())