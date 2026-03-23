def star_pattern() :
    choice = input("Enter 'left' or 'right'").lower()
    if choice == 'left' :
        rows = 5
        for i in range (1,rows + 1) :
            for j in range(i):
                print("* ", end='')
            print()

    elif choice=='right' :
        rows = 5
        for i in range (1,rows + 1) :
            for k in range(rows-1) :
                print("  " , end="")
            for j in range(i):
                print("* ", end='')
            print()
star_pattern()
 