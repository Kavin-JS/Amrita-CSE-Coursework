#CH.SC.U4CSE24119

print("Enter array elements:")

arr = list(map(int, input().split()))

n = len(arr)

result = []

for i in range(1, n + 1):
    count = 0

    for j in arr:
        if j == i:
            count += 1

    result.append(count)

print("Frequency array:", result)