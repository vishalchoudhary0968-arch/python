#def funtion()
   
   #code

#funtion call()


# def max_min() :
#     num1 = int(input("enter the number"))
#     num2 = int(input("enter the number"))
#     if (num1>num2) :
#         print("num1 is maximum and num2 is minimum")
#     else :
#         print("num2 is max and num1 is minimum")
# max_min() 

user =input("enter the left triangle and right triangle ")
if user== "left triangle" :
    rows =6 
    for i in range(1,rows) :       
     for k in range(rows-i) :
       print(" ",end="")
     for j in range(i) :
        print(" *" ,end="")
     print()

elif user == "right triangle":
    rows=6
    for i in range(2,rows) :       
      for k in range(rows-i) :
        print("  ",end="")
      for j in range(i) :
        print(" *" ,end="")
      print()
   

