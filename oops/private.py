#private salary kisi ko batana nhi 
class Employee :
    company_name = 'TCS'

    def __init__(self,name , id , salary ):                     #constructor ka name
        self.name = name
        self.id = id
        self.__salary = salary  #kisi bhi variable ke ander double andercods laga kar private bana sakte h
    
    def get_data(self):
        print(self.name)
        print(self.id)
        print(self.__salary)


e1 = Employee("vishal",223,8786)
# e1.name = 'vishal'
# e1.id=  123
e1.get_data()
# print(e1.name)
# print(e1.id)
# print(e1.salary)
#private ko direct acces nhi kar sakte h 
