# CH.SC.U4CSE24119

def LargeSmallSum(arr):
    n = len(arr)

    if n == 0 or n <= 3:
        return 0

    even = []
    odd = []

    for i in range(n):
        if i % 2 == 0:
            even.append(arr[i])
        else:
            odd.append(arr[i])

    even.sort()
    odd.sort()

    return even[-2] + odd[1]

arr = list(map(int, input().split()))
print(LargeSmallSum(arr))
