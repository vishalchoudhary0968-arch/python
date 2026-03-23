import module_1    # ye puri file ko leaayega sari chizeee chahiye to 
c = module_1.sum(10,20) 
# c = sum(30,40)
print(c)

# a = module_1.square(10)
# b = module_1.cube(20)

# print(a)
# print(b)

# from module_1 import cube    #particular funtion
# a = cube (20)
# print(a)

from module_1 import cube, name 
a = cube(10)
print(a)
print(name)