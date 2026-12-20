try:
    a=int(input("1st VALUE"))
    b=int(input("2nd VALUE"))
    c=a/b
    print(c)
except ZeroDivisionError:
    print("please select your corret number")
except ValueError: 
    print("please select only number")