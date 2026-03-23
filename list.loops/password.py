# correct_password = "vishal123"

# password = input("Enter your password:- ")

# if(correct_password == password):
#     print("your password is correct :-",password)

# else:
#    print("your password is incorrect try again :-",password)

create_password = input("Create your password :-")
login_password = input(" Enter your Login password:- ")
limit  = 2
  
while  create_password != login_password :
    if limit == 0:
        break
    login_password = input(f"trial limit left : {limit} \nIncorect password ,please enter the again:")
    limit -=1

if limit == 0 :
   print("limitn exceed 🥰")
else:
    print("your password correct 😎")    

# correct_password = "vishal123"
# password = input("enter password :-")

# while correct_password != password :
    
#     password = input("enter your password :-")

# print("your password is correct :")