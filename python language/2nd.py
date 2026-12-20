name="python"
print(len(name))#kota okhor ache
print(name[0])
print(name[3])#3rd bracket er modhe je sokha ta thakbe sei okhor tha dekhabe
print(name[-1])
print(name[-2])
a="hi"
print(a*3)
print((a+" ")*3)#space deoar jonno
data="python"
print(data.upper())
print(data[2]+data[3]+data[4])
name="computer"#index 0 theka st hoi
print(name[::4])
print(name[::2])#:: mane skip ekhane 2 okhor skip 
print(name[:4])
print(name[2:])
print(name.startswith("jk"))
print(name.endswith("er"))
data="banana"
print(data.count('a'))
x="python"
print(x.find("t"))
x="banana"
print(x.find("a"))
print(x.find("x"))
print(x.find("na"))
x="botabol"
print(x.find("ol"))
print(x.index("o"))
a=[1,2,3,4]
print(a[0])
a[3]=14
print(a)
x="python"
print(x[2:4])
print(x[-20::4])
print(x[-20::])
a=5
b=a 
print(a,b)
a=6
print(a,b)
a=[1,2,3,4]
b=a
print(a,b)
a[3]=114
print(a,b)
a=[1,2,3,4]
b=a
c=[1,2,3,4]
print(a,b,c)
print(a==b)
print(b==c)
print(a==c)
print(a is b)
print(a is c)
print(b is c)
a="py"
b="thon"
print(a+b=="python")#value check korcheee
x="anupam das"
print(x.replace("das","roy"))
x="banana"
print(x.replace("a"," ",2))
print(x.replace("a",""))
s="mississippi"
print(s.count('i'))
print(s.count("iss"))
print(s.count("issi"))
s="abc"*0
print(len(s))
print(s)
a=[[1,2],[3,4]]#nasted list
print(a[1][0])
for i in a:
    for j in i:
        print(j,end="")
    print()
