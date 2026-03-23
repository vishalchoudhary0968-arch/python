class parent :
    a=10

class child1(parent) :
    b = 20
    #a


class child2(parent):
     c = 30
     #a

class gramdchild(child1):
    #a,b
    d = 70


g1 = gramdchild()
print(g1.a,g1.b,g1.d)

#hirarachical + kisi ak ka grandchild