#CH.SC.U4CSE24119

print("Enter coin denominations:")

coins = list(map(int, input().split()))

print("Enter target sum:")

target = int(input())

dp = [0] * (target + 1)

dp[0] = 1

for coin in coins:
    for i in range(coin, target + 1):
        dp[i] += dp[i - coin]

print("Number of ways:", dp[target])