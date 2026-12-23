# CH.SC.U4CSE24119

def dfs(mat, visited, i, j, n, m):
    if i < 0 or j < 0 or i >= n or j >= m:
        return False

    if mat[i][j] == 0 or visited[i][j]:
        return True

    visited[i][j] = True

    up = dfs(mat, visited, i - 1, j, n, m)
    down = dfs(mat, visited, i + 1, j, n, m)
    left = dfs(mat, visited, i, j - 1, n, m)
    right = dfs(mat, visited, i, j + 1, n, m)

    return up and down and left and right

n = int(input())
m = int(input())

mat = []

for i in range(n):
    mat.append(list(map(int, input().split())))

visited = [[False] * m for _ in range(n)]

count = 0

for i in range(n):
    for j in range(m):
        if mat[i][j] == 1 and not visited[i][j]:
            if dfs(mat, visited, i, j, n, m):
                count += 1

print(count)
