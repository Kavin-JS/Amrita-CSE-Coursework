#CH.SC.U4CSE24119

print("Enter array elements:")

arr = list(map(int, input().split()))

print("Enter target value:")

target = int(input())

found = False

n = len(arr)

for i in range(n):
    for j in range(i + 1, n):
        if arr[i] + arr[j] == target:
            found = True

print(found)