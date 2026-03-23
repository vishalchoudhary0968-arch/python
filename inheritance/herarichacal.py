class Employee :
    name = 'user'
    id = 12
    salary = 1231

class programer(Employee) :
    skills = 'phthon'

class Accountant(Employee ) :
    software =['tallu','spp']

p1 = programer
print(p1.name)
print(p1.id)
print(p1.salary)
print(p1.skills)

print('--------------------------------------------')

p2 =Accountant
print(p2.name)
print(p2.id)
print(p2.salary)
print(p2.software)

#ak parent ke 2 child hirarichical