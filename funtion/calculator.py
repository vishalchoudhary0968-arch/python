def calculator(num1,num2,op):
    if op == '+' :
      print(num1+num2)
    elif op == '-' :
       print(num1 - num2)
    elif op == '*' :
       print(num1 * num2)
    elif op == '/' :
       print(num1 / num2)
    else :
       print("enter invalid number")
calculator(2,5,'*')
calculator(2,5,'+')
calculator(2,5,'-')
calculator(2,5,'/')