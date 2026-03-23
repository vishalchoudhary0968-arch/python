num = int(input("Enter your number"))
i=2
prime = True 
while i < num :    # i jo 2 se start hoga or num-1 tak chalega
    # print(i)
    if num % i == 0:
        prime = False
        break
    i +=1

if prime: 
    print(f"{num} yes" )
else:
    print(f"{num} not ")
