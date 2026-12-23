#CH.SC.U4CSE24119

print("Enter array elements (0s and 1s):")

arr = list(map(int, input().split()))

max_len = 0

n = len(arr)

for i in range(n):
    zeros = 0
    ones = 0

    for j in range(i, n):
        if arr[j] == 0:
            zeros += 1
        else:
            ones += 1

        if zeros == ones:
            length = j - i + 1

            if length > max_len:
                max_len = length

print("Length of longest subarray:", max_len)