# CH.SC.U4CSE24119

def dfs(mat, visited, i, j, n, m):
    if i < 0 or j < 0 or i >= n or j >= m:
        return 0

    if visited[i][j] or mat[i][j] == 0:
        return 0

    visited[i][j] = True

    count = 1

    count += dfs(mat, visited, i + 1, j, n, m)
    count += dfs(mat, visited, i - 1, j, n, m)
    count += dfs(mat, visited, i, j + 1, n, m)
    count += dfs(mat, visited, i, j - 1, n, m)

    return count

n = int(input())
m = int(input())

mat = []

for i in range(n):
    mat.append(list(map(int, input().split())))

visited = [[False] * m for _ in range(n)]

groups = []

for i in range(n):
    for j in range(m):
        if mat[i][j] == 1 and not visited[i][j]:
            groups.append(dfs(mat, visited, i, j, n, m))

groups.sort(reverse=True)

suresh = 0

for i in range(1, len(groups), 2):
    suresh += groups[i]

print(suresh)
