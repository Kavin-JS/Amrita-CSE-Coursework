# CH.SC.U4CSE24119

n = int(input())

a = list(map(int, input().split()))
b = list(map(int, input().split()))

sum1 = 0
sum2 = 0

result = []

for i in range(n):
    if a[i] % 2 != 0:
        sum1 += a[i]

    if b[i] % 2 != 0:
        sum2 += b[i]

    result.append(max(sum1, sum2))

print(*result)
