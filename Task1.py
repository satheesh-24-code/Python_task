# Task:1

# arr = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
# target=23
# left=arr[0]
# right=len(arr)-1
# c=0
# result=-1
# while left <= right:
#     middle=(left+right)//2
#     c=c+1
#     if arr[middle]==target:
#         result=middle
#         break
#     elif arr[middle]<target:
#         left=middle+1
#     else:
#         right=middle-1

# if result != -1:
#     print(result)
# else:
#     print(target)
# print("commparison",c)

# Task:2


# years = [2000, 2004, 1900, 2023, 2024]
# for i in range(len(years)):
#     if years[i] % 400 == 0:
#         print(years[i], "Leap Year")
#     elif years[i] % 4 == 0 and years[i] % 100 != 0:
#         print(years[i],"Leap year ")
#     else:
#         print(years[i],"Not a leap year")


# Task:3


words = ["banana", "apple", "cherry", "mango"]

small = words[0]

for i in range(1, len(words)):
    for j in range(len(words[i])):
        if j >= len(small):
            small = words[i]
            break

        if words[i][j] < small[j]:
            small = words[i]
            break

        elif words[i][j] > small[j]:
            break

print(small)


