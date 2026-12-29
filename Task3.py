# Task:1
# arr = [4, 1, 4, 8, 2, 4, 10, 1]
# a = 3
# b = 7
# total = 0
# for i in range(len(arr)):
#     if arr[i] >= a and arr[i] <= b:
#         total = total + arr[i]
# print(total)

# Task:2
# usages = [350, 150, 100]
# total = 0
# for i in range(len(usages)):
#     units = usages[i]
#     if units <= 100:
#         bill = units * 8
#     elif units <= 300:
#         bill = (100 * 8) + (units - 100) * 12
#     else:
#         bill = (100 * 8) + (200 * 12) + (units - 300) * 15
#     total = total + bill
# print(total)


# Task:3

arr = [10, 20, 30, 40, 50, 60, 70]
target = 20

low = 0
high = len(arr) - 1
count = 0

while low <= high:
    mid = (low + high) // 2

    count = count + 1
    if arr[mid] == target:
        break
    elif arr[mid] < target:
        low = mid + 1
    else:
        high = mid - 1
print(count)