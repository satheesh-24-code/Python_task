# Task:1

# a = 12
# b = 18
# c = 24
# small = min(a, b, c)
# for i in range(1, small + 1):
#     if a % i == 0 and b % i == 0 and c % i == 0:
#         gcd = i
# print(gcd)


# Task:2
# n = [10, 20, 30, 40, 50, 60, 70]
# target = 50

# low = 0
# high = len(n) - 1
# c = 0

# while low <= high:
#     mid = (low + high) // 2
#     c += 1

#     if n[mid] == target:
#         print("Element found")
#         break

#     elif target > n[mid]:
#         low = mid + 1

#     else:
#         high = mid - 1

# else:
#     print("Element not found")

# print("Comparisons:", c)


# Task:3

items = ["M 3", "J 1", "T 2"]

total = 0

for item in items:
    product = item[0]
    quantity = int(item[2])

    if product == "M":
        price = 500

    elif product == "J":
        price = 3000

    elif product == "T":
        price = 1500

    elif product == "P":
        price = 10

    total = total + (price * quantity)

print(total)