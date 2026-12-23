# CH.SC.U4CSE24119

arr = list(map(int, input().split()))
north = 0
count = 0
for i in arr:
    if i == 0:
        north += 1
    else:
        count += north
print(count)
