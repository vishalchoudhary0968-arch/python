
numbers = [23,45,78,88,54,87,100]
#index     0  1  2  3  4  5  6
f_max = max(numbers)
index_no = numbers.index(f_max)

numbers[index_no]=0
print(numbers)
s_max = max(numbers)
print(s_max)
print("-----------------------------------------------------------------------")

numbers = [23,45,78,88,54,87,100]
numbers.pop(numbers.index(max(numbers)))
second = max(numbers)
print(second)

