# CH.SC.U4CSE24119

n = int(input())
m = int(input())
p = int(input())
k = int(input())
j = int(input())

banana = m // k
if m % k != 0:
    banana += 1

peanut = p // j
if p % j != 0:
    peanut += 1

eaten = banana + peanut

left = n - eaten

if left < 0:
    print(0)
else:
    print(left)
