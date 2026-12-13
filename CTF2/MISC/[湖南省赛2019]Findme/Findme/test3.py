import itertools
import base64

p1 = "ZmxhZ3s0X3"
p2 = "1RVcmVfc"
p3 = "3RlZ30="
p4 = "cExlX1BsY"
p5 = "Yzcllfc0lN"

parts = [p1, p2, p4, p5]

for nums in itertools.permutations(parts):
    com = "".join(nums) + p3
    try:
        res = base64.b64decode(com).decode()
        if "flag" in res or '{' in res:
            print(res)
    except:
        pass