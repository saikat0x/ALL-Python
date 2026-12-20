saikat={"name":"S.Majumder",
        "age":19,
        "dept":"Btech"
}
print(saikat)
for key,value in saikat.items():
    print(key,":",value)

for key in saikat.keys():#only key gulo print kore
    print(key)

list=["name","age","address"]
answer=["saikat",80,"habra"]
fullanswer=dict(zip(list,answer))
print(fullanswer)
