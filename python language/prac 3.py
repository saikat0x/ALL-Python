a="saikat"
print(a)
saikat={"name":"S.Majumder",
        "age":19,
        "dept":"Btech"
}
print(saikat["name"])
print(saikat)
saikat.get("name")#name value add korar arekta podhoti
print(saikat)
saikat["address"]="habra"#dictationary te value add korlam
print(saikat)
saikat.pop("name")#name value delete korar arekta podhoti
print(saikat)
del saikat["dept"]
print(saikat)
saikat.clear()
print(saikat)