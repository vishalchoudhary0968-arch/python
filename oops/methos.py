
class Employee :
    #class variables
    name = 'User'
    id = 1
    salary = 0

    def get_data(self):
        print(self.name)                 
        print(self.id)
        print(self.salary)
        
e1 = Employee()
e1.name = 'durga'
e1.get_data()

e2 = Employee()
e2.get_data()


# class ke ander funtion h use methoderds bolenge jo bhi class ke ander bante h use member funtion or methoads bolte h