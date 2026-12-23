#CH.SC.U4CSE24119

print("Enter number of people:")

n = int(input())

mat = []

print("Enter matrix elements:")

for i in range(n):
    row = list(map(int, input().split()))
    mat.append(row)

celebrity = -1

for i in range(n):
    knows_anyone = False
    known_by_all = True

    for j in range(n):
        if i != j and mat[i][j] == 1:
            knows_anyone = True

        if i != j and mat[j][i] == 0:
            known_by_all = False

    if not knows_anyone and known_by_all:
        celebrity = i
        break

print("Celebrity Index:", celebrity)