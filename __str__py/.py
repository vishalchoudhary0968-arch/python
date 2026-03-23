class product :
    def __init__(self,name,price, quantity , describtion):
        self.name = name
        self.price = price
        self.quantity = quantity
        self.describtion = describtion
        
    def __str__(self):                                   # ye name print karne ke liye use hota h 
        return self.name

p1 = product( 'samsang s34 ilyra' , 123444 , 32, 'this is the mobile')
p2 = product( 'vivo y 15' , 123444 , 32, 'this is vivo moble')
print(p2)
print(p1)
        



    # name = ' samsung s25 ultra'
    # price =150000
    # quantity = 20
    # describtion = ' this is mobile  jnvgh us lkbhtydgjbec '


