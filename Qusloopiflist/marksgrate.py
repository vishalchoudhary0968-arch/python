#                               #1 even and old
# Num = 50
# if Num % 2 == 0 :
#     print('even')
# else:
#     print("old")
# print("--------------------------------------------------------------")

                   #2 using while loop
# i=1
# while i<=50 :
#     if i % 2 == 0:
#          print(i)
#     i +=1


# print("--------------------------------------------------------------")

                 
                  # 3. Largest among Three Numbers

# a = float(input("Enter first number: "))
# b = float(input("Enter second number: "))
# c = float(input("Enter third number: "))
# largest = max(a, b, c)
# print("Largest number is:", largest)


# print("--------------------------------------------------------------")



                               # 4. Grade Calculation

# marks = []
# for i in range(5):
#                                                          #i = 0
#                                                          #while i < 5 : 
#     mark = int(input("enter the number :="))
#     marks.append(mark)
#                                                         # i +=1

# total = sum(marks)
# average = total / 5

# if average >= 90:
#     grade = 'A'
# elif average >= 80:
#     grade = 'B'
# elif average >= 70:
#     grade = 'C'
# elif average >= 60:
#     grade = 'D'
# else:
#     grade = 'F'

# print("Total Marks:", total)
# print("Average Marks:", average)
# print("Grade:", grade)
# print(marks)


# list = [10,20,30,40]
# total =sum(list)

# print(total)
# print("-------------------------------------------------------------------")

                        #5. this is age based and catagrise

# Age = int(input("Enter your age :"))
# if Age <= 1:
#     print("baby")
# elif Age <=12 :
#     print("child")

# print("--------------------------------------------------------------")

                 #6. Find Max and Min b/w two numbers (take input from the user

# num = int(input("enter the first number "))
# num1 = int(input("enter the second number "))
# print(f"maximum mumber is {max(num,num1)}")
# print(f"maximum mumber is {min(num,num1)}")

# print("-----------------------------------------------------------------")

            # 7 Sum of all even numbers in a list

# numbers = [2,2,2,5,7,9,7]
# sum =0
# # print(numbers[0])
# for i in range(len(numbers)-1):
#     if numbers[i] % 2 == 0 :
#         sum += numbers[i]
# print(sum)
 
# print("-----------------------------------------------------------------")
                        

        # 8 Count occurrences of a specific element

# numbers  = [2,3,4,4,5,5,3,4,4,3]
# target = int(input("Enter your number :"))
# count = 0
# i = 0
# size = len(numbers)
# while i < size:
#     if numbers[i] == target:
#      count+=1
#     i+=1
# print(f"the {target} is {count} times")

# print("-----------------------------------------------------------------")


                             # 9. Remove duplicate elements from a list
# numbers= [1, 2, 2, 3, 4, 4, 5]
# unique_numbers = list(set(numbers))
# print("List after removing duplicates:", unique_numbers)

# print("-----------------------------------------------------------------")
                          
                       #10. it is ascending or not

# numbers = [1,2,3,4,1,6]
# ascending =  True 

# for i in range(len(numbers)-1):
#     if numbers[i]  > numbers[i+1] :
#         ascending = False
#         break
# if ascending :
#     print("jay ho")
# else:
#     print('not beta' )

# print("-----------------------------------------------------------------")


                             # 11. Find the second largest number in a list
         
# numbers = [10,20,30,40,50,60]
# max_f = max(numbers)
# print(max_f)
# index_no =numbers.index(max_f)
# print(index_no)
# numbers[index_no] = 0              
# print(numbers)
# s_max = max(numbers)
# print(s_max)

# print("-----------------------------------------------------------------")


                                     #12.Remove duplicate elements

# numbers = [2,3,45,12,2,2,2,3,3,34]
# uniqe=list(set(numbers))               #using set() funtion
# print(uniqe)
         
                                        #using for loop
                                       
# numbers = [2,3,45,12,2,2,2,3,3,34]
# uniqe = []                 # it is empty and store only only one copy of each numbers
# for i in numbers :
#     if i not in uniqe :     # uniqe ki jagh koi bhi variable name le sakte h
#         uniqe.append(i)
# print(uniqe)

# print("-----------------------------------------------------------------")


             #13.list me se integar print karvana h

# list = ["vishal",1,3,5,6,True,48.1]

# for i in list :
#     if type(i)== int:
#         print(i)


# list = ["vishal",1,6,3,4,5,7,True,48.1]
# marks = []
# #  Iterate over a copy of the list to avoid skipping elements while removing

# for i in list [:] :  #full copy of list [:] isko hum slice notation bolte h
#     if type(i) == int:
#         marks.append(i)
#         list.remove(i)
# print(marks)
# print(list)


# list = ["vishal",1,6,3,True,48.1]
# newlist = []
# for i in list[:]:  
#     if type(i) == int:
#         newlist.append(i)
#         # print(list.index(i))
#         list.pop(list.index(i))
# print(newlist)
# print(list)