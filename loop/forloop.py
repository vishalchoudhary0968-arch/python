#this is for loop syntax
# for var in range(start,end) : 
#     code

# for i in range(1,10) :
#     print(i)
list = [1,2,4,5,5,5,3,4]
for i in list :
    print(i)  #aise bhi likh sakte h or 
    print(list[i]) # aise bhi

print("=================================================================")

#this is while loop syntax 


numbers = [13,34,45,66,78,86]
size = len(numbers)
i=0
while i < size :
    print(numbers[i])
    i+=1
