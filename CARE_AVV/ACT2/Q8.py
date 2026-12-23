# CH.SC.U4CSE24119

arr = list(map(int, input().split()))
result = []
zero = 0
for i in arr:
    if i != 0:
        result.append(i)
    else:
        zero += 1
for i in range(zero):
    result.append(0)
print(*result)
