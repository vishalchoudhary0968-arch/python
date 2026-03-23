             #13.list me se integar print karvana h

list = ["vishal",1,3,5,6,True,48.1]

for i in list :
    if type(i)== int:
        print(i)


list = ["vishal",1,6,3,4,5,7,True,48.1]
marks = []
#  Iterate over a copy of the list to avoid skipping elements while removing

for i in list [:] :  #full copy of list [:] isko hum slice notation bolte h
    if type(i) == int:
        marks.append(i)
        list.remove(i)
print(marks)
print(list)


list = ["vishal",1,6,3,True,48.1]
newlist = []
for i in list[:]:  
    if type(i) == int:
        newlist.append(i)
        # print(list.index(i))
        list.pop(list.index(i))
print(newlist)
print(list)