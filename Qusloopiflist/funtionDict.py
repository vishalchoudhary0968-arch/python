def create_employe() :
    name = input('enter you name :')
    id = int(input('enter you id :'))
    salary=float(input('enter you salary :'))

    employee = {
        "name" :name,
        "id" : id,
        "salary" : salary
        
    }
    return employee
def get_data(employee) :
    for key,value in employee.items():
        print(f'{key} of employee is : {value}')
    print("------------------------------------------")
e1 = create_employe()
e2 = create_employe()
get_data(e1)
get_data(e2)
# e3 = create_employe()
# e4 = create_employe()
# e5 = create_employe()








