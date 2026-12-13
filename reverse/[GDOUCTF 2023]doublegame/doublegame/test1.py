# 先写一个dfs
import hashlib


lines = [
    "000000000000000000000",
    "0 0 0 0     0     0 0",
    "0 0 0 00000 00000 0 0",
    "0 0               0 0",
    "0 000 000 0 000 0 0 0",
    "0 0     0 0 0   0 0 0",
    "0 0 0 00000 000 000 0",
    "0 0 0     0   0 0    ",
    "0 000 0 0 000 0 0 0 0",
    "0     0 0 0 0 0 0 0 0",
    "0 00000 000 000 0 0 0",
    "0     0       0   0 0",
    "000 0 0 0 000 0 0 0 0",
    "0 0 0 0 0 0 * 0 0 0 0",
    "0 0000000 0 000 00000",
    "@       0 0         0",
    "0 0 0 0 0 00000000000",
    "0 0 0 0             0",
    "000 0 00000 0 000 000",
    "0         0 0   0   0",
    "000000000000000000000"
]
maze = []
for line in lines:
    if len(line) < 21:
        line = line.ljust(21, ' ')
    maze.append(list(line))


start = end = None
for i, row in enumerate(maze):
    for j, x in enumerate(row):
        if x == '*':
            start = (i, j)
        elif x == '@':
            end = (i, j)



def f_next(pos, row, col):
    x, y = pos
    dirs = []
    if x > 0 and maze[x - 1][y] in [' ', '*']:
        dirs.append((x - 1, y, 'w'))
    if x < row - 1 and maze[x + 1][y] in [' ', '*']:
        dirs.append((x + 1, y, 's'))
    if y > 0 and maze[x][y - 1] in [' ', '*']:
        dirs.append((x, y - 1, 'a'))
    if y < col - 1 and maze[x][y + 1] in [' ', '*']:
        dirs.append((x, y + 1, 'd'))
    
    return dirs

def bfs(satart, end, row, col):
    q = [('', start)]
    vis = {start}
    while q:
        path, pos = q.pop(0)
        if pos == end:
            return path
        for nx, ny, dirs in f_next(pos, row, col):
            if (nx, ny) not in vis:
                vis.add((nx, ny))
                q.append((path + dirs, (nx, ny)))
    
    return None

row = col = 21 
path = bfs(start, end, row, col)

print(path + hashlib.md5(path.encode()).hexdigest() + '13371337')
