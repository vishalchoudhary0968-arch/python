age = int(input("Enter your age "))

if age >= 18 and age <=100 :
    print("you can eligible to drive")

    DL = input("do you have DL?yes or no :")

    if DL == "yes" or DL == "Yes" or DL == "YES":
        print("you can drive")
    elif DL == "no" or DL == "No" or DL == "NO":  
        print("you can't drive")
    else :
        print("invalid value ")

elif age >= 100 :
    print("you can old")

else :
    print("you can't drive")









# yes /Yes/YES      user aise bhi likh sakta alag alag alfabet me 
# no/N0/N0          T0 inko bhi handle karna padta he 