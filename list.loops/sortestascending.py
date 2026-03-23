numbers = [1,2,3,6,7,8] 
ascending = True 

for i in range (len(numbers)-1): 
    
    if numbers[i] > numbers[i+1] :
        ascending = False
        break 

if ascending :
    print("this is assending")
else :
    print("is not aassencng")