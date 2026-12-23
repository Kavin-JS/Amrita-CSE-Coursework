# CH.SC.U4CSE24119

r = int(input())
c = int(input())

mat = []

for i in range(r):
    row = list(map(int, input().split()))
    mat.append(row)

even = []
odd = []

index = 0

for i in range(r):
    for j in range(c):
        if index % 2 == 0:
            even.append(mat[i][j])
        else:
            odd.append(mat[i][j])
        index += 1

even.sort()
odd.sort()

print(even[-2] + odd[-2])
