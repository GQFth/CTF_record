import base64

s = "OFR3c05RTEFKM2Q3QkxqRGlTbWthWExxSXhrZFo3SU5DVWRkOTVFQ2JUSE1VcXpRQk9hc3hqMzRrbHRJMD0="
ans = base64.b64decode(s).decode()
print(ans)

s2 = b"Salted_"
print(base64.b64encode(s2).decode())