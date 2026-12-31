# Task:1

arr = [10, 40, 20, 70, 50]
max = arr[0]
second = arr[0]
for i in range(len(arr)):
    if arr[i] > max:
        second = max
        max = arr[i]
    elif arr[i] > second and arr[i] != max:
        second = arr[i]
print(second)


# Task:2

# emp_names = ["Arun", "Priya", "Rahul", "Sneha"]
# salary = [25000, 45000, 30000, 50000]
# max_salary = salary[0]
# name = emp_names[0]
# for i in range(len(salary)):
#     if salary[i] > max_salary:
#         max_salary = salary[i]
#         name = emp_names[i]
# print(name)



# Task:3

# marks = [25, 65, 80, 35, 90, 40]
# result = []
# for i in range(len(marks)):
#     if marks[i] >= 40:
#         result.append(marks[i])
# print(result)