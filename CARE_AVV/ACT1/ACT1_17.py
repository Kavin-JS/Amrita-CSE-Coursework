#CH.SC.U4CSE24119

print("Enter array elements:")

arr = list(map(int, input().split()))

print("Enter value of m:")

m = int(input())

freq = {}

for i in arr:
    if i in freq:
        freq[i] += 1
    else:
        freq[i] = 1

counts = list(freq.values())

counts.sort()

distinct = len(counts)

for i in counts:
    if m >= i:
        m -= i
        distinct -= 1
    else:
        break

print("Minimum number of distinct IDs:", distinct)