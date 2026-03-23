class Employee() :
    
    # jo common value h usko yha do jo fixed ho yha likho   class variable me banana h 
    company_name = "the prime step"     #ye class variable h sab ke liye same 
    
     # para constractor / setter 
    def __init__(self,input_name,input_id,input_salary):          #yha par hum ne parametar liye 
        self.name = input_name   #aman save hoga nam e
        self.id= input_id
        self.salary = input_salary
        # print("vishal choudhary")      # aapne aap call hota h constractor

      #getter
    def get_data(self):
        print(f" company name{self.company_name}")
        print(f"( employee name :{self.name}")
        print(f"( employe id :{self.id}")
        print(f"( employee salary :{self.salary}")


   #object        
e1 = Employee("aman",1,50)
e1.get_data()

print("==================================")
e2 = Employee("vishal",2,40.4)
e2.get_data()
