# [] list
# () tuple
# {} dictionary key and value
# {}set muteble change car sakte h

# set remove duplicates 
#use for remove duplicate from list tuple 

# numbers = { 1,2,3,45,5,1,1,}
# print(type(numbers))



# duplicate = [1,1,2,3,4,5,2,2,2,1,4,5,6]
# print(type(duplicate))
# remove_duplicate = set(duplicate)       # list ko set me convert
# print(remove_duplicate)

# new_list = list(remove_duplicate)      #set ko list me convert karna h
# print(new_list) 

#string
names = { 'aman','sumit','aman'}
names.add('vishal')     #only  one  can add in set by add

names.update(["anjali","durga"])    #it can add multiple value can pass and alo pass list
print(names)

names.remove('aman')     
names.discard('vishal')     #aagar hoga to dega nhi hoga to error mhi dega
names.pop()   #rendam value delete
names.clear()      #sab delte karv dega