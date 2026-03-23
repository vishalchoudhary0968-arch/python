class rectangle() :
    length = 30 
    breadth = 15

    def get_data(self) :
        print(self.length)
        print(self.breadth)

e1 = rectangle()
e1.length = 60
e1.breadth = 40
e1.get_data()

e2 = rectangle()
e2.get_data()