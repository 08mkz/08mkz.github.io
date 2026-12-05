import json 
f = open("../cases.json", encoding="utf-8")
cases = json.load(f)
f.close()

count = 0
for case in cases:
    if case["client"] == "ТОО Омега":
        count = count + 1
    
print(count)