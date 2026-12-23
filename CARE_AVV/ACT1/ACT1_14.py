#CH.SC.U4CSE24119

print("Enter stream elements:")

arr = list(map(int, input().split()))

temp = []

result = []

for i in arr:
    temp.append(i)
    temp.sort()

    n = len(temp)

    if n % 2 == 1:
        median = float(temp[n // 2])
    else:
        median = (temp[n // 2] + temp[(n // 2) - 1]) / 2

    result.append(median)

print("Medians:", result)