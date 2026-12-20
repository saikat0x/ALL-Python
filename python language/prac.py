a=[10,20,30]
n=10
if(n in a):
  print(a.index(n))
else:
  print("not found")


a=[30,20,10]
n=12
if(n in a):
  print("yes")
else:
  a.sort()
  print(a)

a=[9,7,8]
if(a[-1==0]):
  print(max(a))
else:
  print(min(a))

a=[9,7,8]
if(a[-1%2==0]):
  print("yes")
else:
  print("no")

a=int(input("value"))
if a % 10==5:
  print("yes")
else:
  print("no")