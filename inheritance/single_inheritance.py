class Employee :
    name = ' user'
    id = 12
    salary = 1231

class programer(Employee) :
    skills = 'phthon'
p1 = programer
print(p1.name)
print(p1.id)
print(p1.salary)


print(p1.skills)