#CH.SC.U4CSE24119

print("Enter array elements:")

arr = list(map(int, input().split()))

n = len(arr)

answer = -1

for i in range(n):
    left = True
    right = True

    for j in range(i):
        if arr[j] > arr[i]:
            left = False

    for j in range(i + 1, n):
        if arr[j] < arr[i]:
            right = False

    if left and right:
        answer = arr[i]
        break

print("Result:", answer)