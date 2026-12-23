# CH.SC.U4CSE24119

r, c = map(int, input().split())

mat = []

for i in range(r):
    mat.append(list(map(int, input().split())))

remove_rows = []

for row in mat:
    remove_rows.append(row.index(min(row)))

temp = []

for i in range(r):
    new_row = []

    for j in range(c):
        if j != remove_rows[i]:
            new_row.append(mat[i][j])

    temp.append(new_row)

remove_cols = []

for j in range(c - 1):
    col = []

    for i in range(r):
        col.append(temp[i][j])

    remove_cols.append(col.index(min(col)))

final = []

for i in range(r):
    row = []

    for j in range(c - 1):
        if remove_cols[j] != i:
            row.append(temp[i][j])

    if len(row) > 0:
        final.append(row)

for row in final:
    print(*row)
