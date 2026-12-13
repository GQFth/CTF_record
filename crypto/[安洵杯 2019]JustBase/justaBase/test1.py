import base64

cnt = {'!': '1', '@': '2', '#': '3', '$': '4', '%': '5', '^': '6', '&': '7', '*': '8', '(': '9', ')': '0'}
with open(r"E:\ctf\crypto\[安洵杯 2019]JustBase\justaBase\base.txt", 'r') as f:
    data_ = f.read().strip()

data_ = list(data_)
for i in range(len(data_)):
    if data_[i] in cnt:
        data_[i] = cnt[data_[i]]

print(s := ''.join(data_))

print(base64.b64decode(s))