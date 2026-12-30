# Task:1

# text = "Hello World!"
# count = 0
# for i in text:
#     if text[i]=="a" or text[i]=="e" or text[i]=="i"  or text[i]=="i" or text[i]=="o" or text[i]=="u":
#         count += 1
            
# print(count)

# Task:2
# n = 7
# count = 0

# if n <= 1:
#     print("Not a Prime Number")
# else:
#     for i in range(1, n + 1):
#         if n % i == 0:
#             count += 1

#     if count == 2:
#         print("Prime Number")
#     else:
#         print("Not a Prime Number")

# Task:3

n = [10, 20, 30, 20, 30, 40, 40, 40]
maximum = n[0]
count = 0
for i in n:
    if i > maximum:
        maximum = i
        count = 1
    elif i == maximum:
        count += 1
print("Maximum number:", maximum)
print("Occurrences:", count)