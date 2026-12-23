#CH.SC.U4CSE24119

print("Enter array elements:")

arr = list(map(int, input().split()))

minimum = arr[0]

for i in arr:
    if i < minimum:
        minimum = i

print("Minimum element:", minimum)