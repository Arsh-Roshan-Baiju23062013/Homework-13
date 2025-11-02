valid=False
while not valid:
    try:
        n=int(input("Enter a Age(I will check if it is even or odd): "))
        if n%2==0:
            print("It is Even")
        else:
            print("It is ODD")
        valid=True
    except ValueError:
        print("Invalid")