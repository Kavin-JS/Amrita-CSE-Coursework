# CH.SC.U4CSE24119

def non_decreasing(arr):
    for i in range(len(arr) - 1):
        if arr[i] > arr[i + 1]:
            return False
    return True

arr = list(map(int, input().split()))

count = 0

while not non_decreasing(arr):
    min_sum = arr[0] + arr[1]
    index = 0

    for i in range(len(arr) - 1):
        s = arr[i] + arr[i + 1]

        if s < min_sum:
            min_sum = s
            index = i

    new_arr = []

    i = 0

    while i < len(arr):
        if i == index:
            new_arr.append(min_sum)
            i += 2
        else:
            new_arr.append(arr[i])
            i += 1

    arr = new_arr
    count += 1

print(count)
