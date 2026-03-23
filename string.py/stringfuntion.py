text = 'This is String.this is something'
# # index  01234567891011    in number
# print(text)
# print(len(text))

# new_text = text[0 : 5]  + text[-9:]  
# print(new_text) 

# # _________________________________________________________________

# print(text.upper())    # capital sab ko
# print(text.lower())    #small sab ko
print(text.title())     
#                         # har word ka first latter capital kar dega
# print(text.capitalize())    # change sentence like

# print(text.swapcase())  #capital ko small or small ko cap

# # string name squre braket [ start : end -1]
print(text[0 : 4])   # ye tukade dega string ke
# print(text[16:  ])     # jha khatam hoga vha tak
# print(text[-9:  ])     #piche se index likte h vo 1 se start hoti h - matlb piche se

# print(text.isprintable())
# print(text.split(','))
# # reverse
# Name = 'gurjar vishal'
# print(Name[::-1])

# value = 'aman123'
# print(value.isalnum)

my_string = "vishal,ravi,ajay,vikas"
print(my_string[7 :11])