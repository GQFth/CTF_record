from Crypto.Util.number import *
import base64

r = ["5MigpI2um6aqt/Vd1a+uV2mlsccB",
     "Nsu/4pB6xVJ5ffatCgOqwNqOamc/",
     "7AUYxgjtGzzdyOVezsNp52RsSEcZ",
     "eJw1jsFOwzAMhl8l8qWbaCvoWpB6",
     "rF861Vn2QT3qE5kBchj1h8TPkXzQ",
     "HRK859C7Sdu0OMZYHi+/S0ejJZRX",
     "Q5M6Dghx4ATiEFJvzdY6k5MRJsS7",
     "tMj+xdo2U1cqK7Jy7ywtkuQygZnP",
     "WbIvJyKMeir8oKvmtjCBJT/0Wwln",
     "49BxiKx8f+L/+4bJem8dQQuvyG5T",
     "0SvHPXI+Y+m+0AOeS/j5BWxxXv8="]

s = "".join(r)

ans = base64.b64decode(s).decode('utf-8', errors='ignore')
print(ans)