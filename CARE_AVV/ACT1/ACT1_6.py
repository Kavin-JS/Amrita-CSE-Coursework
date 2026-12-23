#CH.SC.U4CSE24119

print("Enter first array elements:")

a = list(map(int, input().split()))

print("Enter second array elements:")

b = list(map(int, input().split()))

result = []

for i in a:
    if i not in b:
        result.append(i)

print("Elements present in first array but not in second array:", result)