#CH.SC.U4CSE24119

print("Enter array elements:")

arr = list(map(int, input().split()))

n = len(arr)

for i in range(n - 1):
    if arr[i] != 0 and arr[i] == arr[i + 1]:
        arr[i] = arr[i] * 2
        arr[i + 1] = 0

result = []

for i in arr:
    if i != 0:
        result.append(i)

while len(result) < n:
    result.append(0)

print("Modified array:", result)