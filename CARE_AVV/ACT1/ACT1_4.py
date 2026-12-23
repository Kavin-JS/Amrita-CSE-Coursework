#CH.SC.U4CSE24119

print("Enter array elements:")

arr = list(map(int, input().split()))

arr.sort()

result = []

left = 0
right = len(arr) - 1
while left <= right:
    if left != right:
        result.append(arr[right])
        result.append(arr[left])
    else:
        result.append(arr[left])

    left += 1
    right -= 1

print("Rearranged array:", result)