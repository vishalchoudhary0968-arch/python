# 1 parent uski 1 child h  or us child  ka granchild
class A :
    a = 20 
class B(A):
    pass
    #a

class C(B):
    pass
    #a
b1 = B()
print(b1.a)

c1 = C()
print(c1.a)