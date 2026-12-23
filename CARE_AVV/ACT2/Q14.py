# CH.SC.U4CSE24119

x = int(input())

arr = list(map(int, input().split()))

n = len(arr)

start = 0
curr = 0
ans = n + 1

for end in range(n):
    curr += arr[end]

    while curr > x:
        ans = min(ans, end - start + 1)
        curr -= arr[start]
        start += 1

if ans == n + 1:
    print(0)
else:
    print(ans)
