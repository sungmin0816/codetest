n = int(input())

moves = input().split()

x, y = 1, 1

for direction in moves:
    if direction == 'L':
        nx, ny = x, y - 1
    elif direction == 'R':
        nx, ny = x, y + 1
    elif direction == 'U':
        nx, ny = x - 1, y
    elif direction == 'D':
        nx, ny = x + 1, y
    else:
        continue

    if nx < 1 or ny < 1 or nx > n or ny > n:
        continue

    x, y = nx, ny

print(x, y)