a=5
b=6
c=a+b
print(c)

try:
    a=5
    b=0
    c=a/b
    print(c)# ei porjonto eror ache kina chek kor lam
except ZeroDivisionError:# except er por ja error er name debo
    print("please select your corret number") # tar por setake alada bhabe chinnito kor bo

try:
    a=int(input("1st VALUE"))
    b=int(input("2nd VALUE"))
    c=a/b
    print(c)
except ZeroDivisionError:
    print("please select your corret number")
except ValueError: 
    print("please select only number")
except SyntaxError:
    print("plaese cheack your code")






