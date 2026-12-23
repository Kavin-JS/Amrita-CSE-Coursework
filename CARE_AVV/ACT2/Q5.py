# CH.SC.U4CSE24119

arr = input().split()

found = False

for i in arr:
    if arr.count(i) % 2 != 0:
        print(i)
        found = True
        break

if not found:
    print("All are even")
