
class Employee() :
    
    # jo common value h usko yha do jo fixed ho yha likho   class variable me banana h 
    company_name = "the prime step"     #ye class variable h sab ke liye same 
    
     # defult constractor / setter 
    def __init__(self):       #instance variable   ye jo alag alag value leta sab ke liye aalag
        self.name = 'user'  #hum ne defalt value bana di jo sab ko ye data aasing ho jayega or change bhi kar sakte h
        self.id= 0 
        self.salary = 23
        # print("vishal choudhary")      # aapne aap call hota h constractor

      #getter
    def get_data(self):
        print(self.name)
        print(self.id)
        print(self.salary)


   #object        
e1 = Employee()
print(e1.company_name)
e1.get_data()


e2= Employee()
print(e2.company_name)
e2.get_data()


#slef --> vo objt jo constar

# e1 = Employee()     jitne  employe banyenge sab me ye print likhna padega  iske liye ak or def banaya get_data 
                    #  jo sare emlyoo ko ak bar call kar lo
# print(e1.company_name)
# print(e1.name)
# print(e1.id)
# print(e1.salary)