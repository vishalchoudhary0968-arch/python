class student() :
    name = 'vishal'
    age = 19
    grade = 'A'
    #methods call karne ke liye funtion banaya taki bar bar har object me print likhna pde
    def get_data(self) :
        print(self.name)
        print(self.age)
        print(self.grade)


e1 = student()
e1.name='vinod'
e1.age = 19
e1.grade = "b"    
e1.get_data()



e2 = student()
e2.get_data()