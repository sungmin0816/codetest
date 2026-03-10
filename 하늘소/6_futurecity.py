INF = int(1e9)

n, m = map(int, input().split())

city_map = [[INF] * (n + 1) for _ in range(n + 1)]

for a in range(1, n + 1):
    for b in range(1, n + 1):
        if a == b:
            city_map[a][b] = 0

for _ in range(m):
    a, b = map(int, input().split())
    city_map[a][b] = 1
    city_map[b][a] = 1

x, k = map(int, input().split())


for k_node in range(1, n + 1):
    for a in range(1, n + 1):
        for b in range(1, n + 1):
            city_map[a][b] = min(city_map[a][b], city_map[a][k_node] + city_map[k_node][b])

distance = city_map[1][x] + city_map[x][k]

if distance >= INF:
    print("-1")
else:
    print(distance)