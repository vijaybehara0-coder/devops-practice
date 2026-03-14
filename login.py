username = "admin"
password = "secure123"

def login(user, pwd):
    if user == username and pwd == password:
        print("Login successful!")
    else:
        print("Login failed!")

login("admin", "secure123")
