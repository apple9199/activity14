valid=False
while not valid:
    try:
        user1=int(input("Name a number:"))
        user2=int(input("Name a number:"))
        x=user1/user2
    except ValueError:
        print("You entered an invalid number please try entering a integer")
        user1=int(input("Name a number:"))
        user2=int(input("Name a number:"))
        x=user1/user2
    if x%2==0:
       print("bye")
       valid=True
