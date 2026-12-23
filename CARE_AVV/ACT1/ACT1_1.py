#CH.SC.U4CSE24119

print("Enter array elements:")

arr = input().split()

n = len(arr)

for i in range(n):
    for j in range(i + 1, n):
        if arr[i] + arr[j] < arr[j] + arr[i]:
            arr[i], arr[j] = arr[j], arr[i]

result = ''.join(arr)

print("Largest number:", result)

