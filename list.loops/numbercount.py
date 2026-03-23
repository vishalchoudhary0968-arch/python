
number = [ 1,2,3,4,5,2,2]
i=0
count= 0
size = len(number)
target = int(input("enter number :"))

while i < size :
    if number[i] == target :
        count += 1
    i += 1
print(f"the number {target} occurs {count} times")

