number = [2,4,9,5,7]
even_sum = 0 
i = 0 
while i < len(number) :
    if number[i] % 2 == 0 :
        even_sum += number[i]
    i += 1


print("sum of :", even_sum)

