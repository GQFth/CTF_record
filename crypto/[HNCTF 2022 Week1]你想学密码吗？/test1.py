import Crypto.Util.number as ac
import hashlib
from functools import reduce

nums = sum(len(str(i)) for i in ac.__dict__)
funcs = list(ac.__dict__.keys())
b = reduce(lambda a, b: a + b, [str(i) for i in funcs])
f = hashlib.md5(b.encode()).hexdigest()
print(f)