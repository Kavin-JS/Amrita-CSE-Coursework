# CH.SC.U4CSE24119

arr = input().split()

l = int(input())
h = int(input())

count = 0

for i in arr:
    if i != 'N':
        val = int(i)

        if l <= val <= h:
            count += 1

print(count)
