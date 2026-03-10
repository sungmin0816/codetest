n, m = map(int, input().split())

ice_tray = []
for i in range(n):
    while True:
        line = input()
        if len(line) != m:
            print(f"입력 오류: {m}개의 숫자를 입력해야 합니다. 다시 입력해주세요.")
            continue
        ice_tray.append(list(map(int, line)))
        break

def dfs(x, y):
    if x <= -1 or x >= n or y <= -1 or y >= m:
        return False
    
    if ice_tray[x][y] == 0:
        ice_tray[x][y] = 1
        dfs(x - 1, y) # 상
        dfs(x + 1, y) # 하
        dfs(x, y - 1) # 좌
        dfs(x, y + 1) # 우
        return True 
    return False

result = 0
for i in range(n):
    for j in range(m):
        if dfs(i, j) == True:
            result += 1 

print(result)