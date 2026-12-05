import json 
f = open("../cases.json", encoding="utf-8")
cases = json.load(f)
f.close()

a = []

for case in cases:
    if  case["court"] == "Астана":
        a.append(case["number"])       
print(a)