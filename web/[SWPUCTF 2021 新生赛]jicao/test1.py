# {"x":"wllm"} 我们要对这个进行json编码
import urllib.parse
s = '{"x":"wllm"}'
print(urllib.parse.quote(s))
