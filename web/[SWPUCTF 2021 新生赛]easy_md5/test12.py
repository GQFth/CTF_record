import base64
s = "PD9waHANCiRmbGFnPSdOU1NDVEZ7NGExMzQ5MjEtYTQyMi00NGI4LTk1ODYtYmQwZjVkMzM3ZTY3fSc7"
print(base64.b64decode(s))


import urllib.parse

print(urllib.parse.quote('#'))