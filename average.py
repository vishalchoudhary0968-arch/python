num = int(input("Enter your number"))
sum = num 
count = 1

while num != -1:
    num = int(input("enter your again -1 for exit"))
    if num != -1 :
        sum += num
        count += 1

avg = sum / count

print(f"avg is : {avg}")

  