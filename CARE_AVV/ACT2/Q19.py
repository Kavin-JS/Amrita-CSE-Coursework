# CH.SC.U4CSE24119

arr = list(map(int, input().split()))

n = len(arr)

max_area = 0

for i in range(n):
    min_height = arr[i]

    for j in range(i, n):
        min_height = min(min_height, arr[j])

        area = min_height * (j - i + 1)

        max_area = max(max_area, area)

print(max_area)
