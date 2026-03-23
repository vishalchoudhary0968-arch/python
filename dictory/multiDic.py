user1 = {
    'name' : 'vishal',
    'age' : 20,
    'gender' : 'male',
    'skills' : ['c','c++' ,'python','java',],
}
# print(user1['skills'][2])
user1['name'] = 'aman'
print(user1)





user = {
    'name' : 'vishal',
    'age' : 20,
    'gender' : 'male',
    'skills' : ['c','c++' ,'python','java',],
    'parents' : (),
    'laptop' :{
        'brand': "Dell",
        'model' : "inspiron 14",
        'softwares' : [
            {
                'name ' : 'chrome',
                'version' : '1.0.0'
             },
             {
                 'name ' : 'code blocks',
                 'version' : '20.03'
                
             }
        ]
    }
}

# print(user['laptop']['softwares'][0]['version']) #ye laptop me software me chrome ka version dega // ans 1.0.0
# print(user['laptop']['softwares'][1]['name '])  #ye laptop me software me code blocks ka name dega // ans code blocks