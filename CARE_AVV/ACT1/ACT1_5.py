#CH.SC.U4CSE24119

print("Enter sorted array elements:")

arr = list(map(int, input().split()))

result = []

for i in arr:
    if i not in result:
        result.append(i)

print("Array after removing duplicates:", result)