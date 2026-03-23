# dict_name = {
#     'key1' : value1,
#     'key2'  : value2,
#     'key3'  : value3 
# }
# student_info = ['aman',1,21,True,'python',[1,2,3]]

student_info = {
    'name' : 'aman',
    'id'  :  1,
    'age': 21,
    'fees_status' : True,
    'course' : 'python',
    'marks' : [1,2,3],
    'skills' :['c','c++','python']
}
print(student_info["skills"][2])
# print(student_info)
# print(student_info['name'])
# print(student_info['age'])
# print(student_info['course'])

# student_info['name'] = 'vishal'   #value update karta h 
# print(student_info)

# student_info['new'] = 100   #add new key in dict
# print(student_info)

# print(student_info.keys())    #show you keys all in dict
# print(student_info.values())  #show 

# print(student_info.items())     #ye particular ordar me dict dega  keys 0r value k0 alag alag kar 

for i in student_info.keys():
   print(i,student_info[i])


# for key , value in student_info.items():
#     if key != 'id' :
#       print(f'{key} of student is : {value}')



# my_info = {
#     'name' : 'Vishal choudhary',
#     'age'  : 20,
#     'village'  : "Team Mahidpure",
#     'study'   : 'B.tech',
#     'college'  :'vaishav',
#     'id'      :  23
 
# }
# print(my_info['name'])