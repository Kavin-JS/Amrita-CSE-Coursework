#CH.SC.U4CSE24119

print("Enter array elements:")

arr = list(map(int, input().split()))

print("Enter value of k:")

k = int(input())

arr.sort()

print("Kth smallest element:", arr[k - 1])