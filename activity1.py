
try:
    a=int(input("Please Enter a number:"))
    b=int(input("Please Enter a number:"))
    c= a/b
    print(c)
except ValueError as Apple:
    print("Please enter a number")
    print(Apple)
except ZeroDivisionError:
    print("Please dont divide a number by 0:")
except Exception:
    print("There was an error in your answer")
else:
    print("no exception")
finally:
    print("hi")