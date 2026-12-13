import base64
file_ = r"E:\ctf\web\[羊城杯 2020]easycon\gw2.jpg"
with open(file_, "rb") as f:
    data = f.read()

print(base64.b64encode(data))