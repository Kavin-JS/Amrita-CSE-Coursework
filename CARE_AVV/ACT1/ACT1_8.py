#CH.SC.U4CSE24119

print("Enter first sorted array elements:")

a = list(map(int, input().split()))

print("Enter second sorted array elements:")

b = list(map(int, input().split()))

index = -1

for i in range(len(b)):
    if a[i] != b[i]:
        index = i
        break

if index == -1:
    index = len(a) - 1

print("Index of extra element:", index)