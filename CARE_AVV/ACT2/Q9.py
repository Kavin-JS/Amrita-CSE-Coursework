# CH.SC.U4CSE24119

arr = list(map(int, input().split()))
cost = 0
while len(arr) > 1:
    min_sum = arr[0] + arr[1]
    index = 0
    for i in range(len(arr) - 1):
        if arr[i] + arr[i + 1] < min_sum:
            min_sum = arr[i] + arr[i + 1]
            index = i
    cost += min_sum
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
print(cost)
