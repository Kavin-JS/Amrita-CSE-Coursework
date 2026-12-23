# CH.SC.U4CSE24119

arr = list(map(int, input().split()))

temp = []

for i in arr:
    temp.append(i)

    temp.sort()

    n = len(temp)

    if n % 2 == 1:
        print(float(temp[n // 2]), end=" ")
    else:
        median = (temp[n // 2] + temp[(n // 2) - 1]) / 2
        print(float(median), end=" ")
