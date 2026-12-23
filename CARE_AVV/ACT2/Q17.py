# CH.SC.U4CSE24119

arr = list(map(int, input().split()))

found = False

n = len(arr)

for i in range(n):
    for j in range(i + 1, n):
        for k in range(j + 1, n):
            if arr[i] + arr[j] + arr[k] == 0:
                found = True

if found:
    print("true")
else:
    print("false")
