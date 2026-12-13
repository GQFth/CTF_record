from collections import Counter

with open(r"E:\ctf\misc\[GXYCTF 2019]gakki\flag.txt", "r", encoding="utf-8") as f:
    nums = f.read()

cnt = Counter(nums)
sorted_cnt = sorted(cnt.items(), key = lambda x: x[1], reverse =True)

flag = ''.join([i for i, j in sorted_cnt])
print(flag)