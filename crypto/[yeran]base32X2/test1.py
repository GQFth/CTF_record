import base64
s = "TlNTQ1RGe2Vhc3ljcnlwdG8hISFfYmFzZTY0fQ=="
print(base64.b64decode(s.encode()).decode())