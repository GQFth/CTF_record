import base64

s = "NBQXMZK7MFPW42LDMVPXI4TZ"

print(base64.b64decode(s))
print(base64.b32decode(s))
# print(base64.b16decode(s))
# print(base64.b85encode(s))
