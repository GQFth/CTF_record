from Crypto.Util.number import *
import base64
s = "AMHo7dLxUEabf6Z3PdWr6cOy75i4fdfeUzL17kaV7rG="
s1 = "qaCpwYM2tO/RP0XeSZv8kLd6nfA7UHJ1No4gF5zr3VsBQbl9juhEGymc+WTxIiDK"
s2 = "ABCDEFGHIJKLMNOPQRSTUVWXYZzbcdefghijklmnopqrsthvwxyz0123456789+/"
ans = base64.b64decode(s.translate(str.maketrans(s1, s2)))
print(ans)