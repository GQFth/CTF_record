import re, os

file_ = r"E:\ctf\杂项\时间刺客\附件"

ans = []
for i range(1, 5):
	time_ = int(os.path.getmtime(file_ + f'//{i}.jpg') * 10 ** 9)
	print(time_)
	time_ = str(int(time_ * 2 ** 64 - 1) / 10 ** 9)
	res = re.findall(r'1[0-2][0-9] | [4-9][0-9] | 3[2-9]', time_)
	for c in res:
		ans.append(int(c))

print(bytes(ans).decode())

# flag{T1m3_f1ie5}