users = [
    {"username": "ali"},
    {"username": "sara"},
    {"username": "ali"},
    {"username": "mohammad"},
    {"username": "sara"}
]
new_users=[]
for i in users:
    if i in new_users:
        pass
    else:
        new_users.append(i)
print(new_users)