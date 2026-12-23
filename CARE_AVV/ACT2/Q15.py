# CH.SC.U4CSE24119

arr = list(map(int, input().split()))
x = int(input())

first = -1
last = -1

for i in range(len(arr)):
    if arr[i] == x:
        if first == -1:
            first = i
        last = i

print(first, last)
