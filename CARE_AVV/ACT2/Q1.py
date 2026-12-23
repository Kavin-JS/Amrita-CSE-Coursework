# CH.SC.U4CSE24119

def findCount(arr, length, num, diff):
    count = 0
    for i in range(length):
        if abs(arr[i] - num) <= diff:
            count += 1
    if count == 0:
        return -1
    return count

arr = list(map(int, input().split()))
num = int(input())
diff = int(input())

print(findCount(arr, len(arr), num, diff))
