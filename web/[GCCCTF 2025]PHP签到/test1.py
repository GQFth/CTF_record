import time
import hmac
import hashlib
from urllib.parse import quote

ts = int(time.time())  # 用当前时间戳
mac = hmac.new(b'NULL', f'testQNKCDZO{ts}'.encode(), hashlib.md5).hexdigest()
sig = mac[:6] + '0'*32

url = f"ts={ts}&sig={sig}"
print(url)