users = {
    "admin": "1234",
    "ali": "python",
    "vali": "flask"
}

login = input("Login: ")
password = input("Parol: ")

if login in users:
    if users[login] == password:
        print("Xush kelibsiz")
    else:
        print("Parol noto'g'ri")
else:
    print("Bunday foydalanuvchi yo'q")

count = len(users)

print("Foydalanuvchilar soni:", count)

for user in users:
    print("User:", user)
