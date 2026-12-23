#CH.SC.U4CSE24119

print("Enter value of K:")

k = int(input())

print("Enter array elements:")

arr = list(map(int, input().split()))

freq = {}

for i in range(len(arr)):
    num = arr[i]

    if num in freq:
        freq[num] += 1
    else:
        freq[num] = 1

    temp = list(freq.keys())

    temp.sort(key=lambda x: (-freq[x], x))

    print(*temp[:k])