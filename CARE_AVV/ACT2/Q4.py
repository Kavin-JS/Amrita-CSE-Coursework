# CH.SC.U4CSE24119

arr = list(map(int, input().split()))

count = 1
maxi = arr[0]

for i in range(1, len(arr)):
    if arr[i] > maxi:
        count += 1
        maxi = arr[i]

print(count)
