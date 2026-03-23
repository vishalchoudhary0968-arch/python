num = int(input("Enter your number"))
max_num = num  #20
while num != -1:
    num = int(input("enter your again -1 for exit"))   # yha par tu jo dalega  40 ,59,200

    if(num >max_num):              #compaire karega kya num 20 se bada h  #agar nhi h to conditio nhi chalegi

        max_num = num         #ha 20 num ae bada h 
          #20       
    
print(f'{max_num}')
  