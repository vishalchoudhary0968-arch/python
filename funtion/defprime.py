
def prime_list(numbers):
    prime_list =[]
    for i in numbers :
        flag = True 
        for j in range(2,i) :
            if i % j == 0:
                flag = False
                break
    if flag == True :
        prime_list.append(i)
    return prime_list
number_list = [7,8,5,4,2,3,9,13,17]
prime = prime_list(number_list)
print(prime)

                
