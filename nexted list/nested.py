#   index      0  1 2    0 1 2    0 1 2       internal index 
nestedlist = [ [1,2,3], [4,5,6], [7,8,9] ]
#index            0        1        2               nested index

nestedlist =  [
#idx  0 1 2
     [1,2,3],  #0
     [4,5,6],  #1
     [7,8,9]   #2 
]
# for i in nestedlist :       #outer vala row ke liye 
#     for j in i :            #inner vala coloum ke liye
#         print(j) 

for row in range(len(nestedlist)):
    for coloum in range(len(nestedlist[row])) :
        print(nestedlist[row][coloum])


# print(nestedlist)    #puri print hogi nested list

# print(nestedlist[0][2]) 
# 
#      