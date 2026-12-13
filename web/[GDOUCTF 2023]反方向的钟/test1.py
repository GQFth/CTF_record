import base64
s = "PD9waHANCiRmbGFnID0gIk5TU0NURnthMzZlMjRkYS0zNzdkLTRjYTItOWIzNi02M2MyMjg5YzE0ZjZ9IjsNCj8+DQo="
print(base64.b64decode(s.encode()))