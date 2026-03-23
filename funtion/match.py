# use when we know the operation
# match user :
#     case value1 :
#         print()
#     case value2 :
#         print()
#     case value3 :
#         print()
#     case _  defalut case :
#             print()
def calcu(num1,num2,op) :
    match op :
        case '+' :
            print(num1 + num2  )
        case '-':
            print(num1-num2)
        case _ :
            print("enter invalid number")
calcu(1,2,"+")