students = [
    {"name": "Harry", "score": 80},
    {"name": "Ron", "score": 65},
    {"name": "Hermione", "score": 95},
    {"name": "Draco", "score": 70}
]
sum=0
best=0
l=""
for i in students:
    a=0
    if i.get("score")>70:    
        print(i["name"])
    sum+=i.get("score")
    if best<i.get("score"):
        best=i.get("score")
        l=i.get("name")
sum=sum/len(students)
print(sum)
print(l)