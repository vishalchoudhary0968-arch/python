
number = [1,2,3,4,5,6,7,8]

start = 0

end = len(number) - 1

print(number[start])
print(number[end])

while start < end:
    temp = number[start] 
    number[start] = number[end] 
    number[end] = temp 
    start +=1
    end -= 1
print(number)
