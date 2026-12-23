#CH.SC.U4CSE24119

print("Enter array elements:")

arr = list(map(int, input().split()))

even = []
odd = []

for i in range(len(arr)):
    if i % 2 == 0:
        even.append(arr[i])
    else:
        odd.append(arr[i])

even.sort()
odd.sort(reverse=True)

result = even + odd

print("Modified array:", result)