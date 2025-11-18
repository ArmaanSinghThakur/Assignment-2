logged_user = ''
logged = False

users= {"id": [],
        "name": [],
        "password": [],
        "DOB": [],
        "city" : [],
        "state": [],
        "gender": [],
        }

def register():
    id= len(users["id"])
    name = input("Enter your Name: ")
    ask= True
    while ask == True:
        if name in users["name"]:
            print("User already exist enter new name.")
            name= input("Enter your Name: ")
        else:
            ask= False
    else:

        DOB= input("Enter your date of birth: ")
        city= input("Enter your city: ")
        state= input("Enter your state: ")
        gender= input("Enter your Gender: ")
        password= input("Enter your password: ")
        conf= input("Confirm your password: ")
        ask= True
        while ask:
            if password== conf:
                print("You have been registered successfully.")
                ask= False
            else:
                print("Password did not match please enter again.")
                conf= input("Confirm your password: ")
        else:
            users["id"].append(id)
            users["name"].append(name)
            users["DOB"].append(DOB)
            users["city"].append(city)
            users["state"].append(state)
            users["gender"].append(gender)
            users["password"].append(password)


def login():
    user= input("Enter username: ")


    if user in users["name"]:
        a=users["name"].index(user)
        password = input("Enter Password: ")
        if password==users["password"][a]:
            print("Logged In Successfully. ")
            logged= True

        else:
            print("Wrong password Try Again")
    else:
        print("Enter Correct user name User not Found!")

    return logged


def show_profile():
    global logged
    if logged== False:
        logged= login()
        user = input("Enter username: ")
        if user in users["name"]:
            a = users["name"].index(user)
            for i in users:
                if str(i) == "password":
                    continue
                else:
                    print(i, users[str(i)][a])
    elif logged== True:
        user = input("Enter username: ")
        if user in users["name"]:
            a = users["name"].index(user)
            for i in users:
                if str(i)== "password":
                    continue
                else:
                    print(i, users[str(i)][a])
        logged= True
    else:
        print(logged)

    return logged
def update():
    user = input("Enter username: ")
    if user in users["name"]:
        id = users["name"].index(user)

        DOB = input("Enter Updated date of birth: ")
        city = input("Enter Updated city: ")
        state = input("Enter Updated state: ")
        gender = input("Enter Updated Gender: ")
        password = input("Enter Updated password: ")
        conf = input("Confirm your Updated password: ")
        ask = True
        while ask:
            if password == conf:

                ask = False
            else:
                print("Password did not match please enter again.")
                conf = input("Confirm your Updated password: ")
        else:
            users["name"][id] = user
            users["DOB"][id] = DOB
            users["city"][id] = city
            users["state"][id] = state
            users["gender"][id] = gender
            users["password"][id] = password
            print("Profile Updated Successfully.")

def update_profile():
    global  logged
    if logged== False:
        logged= login()
        update()
    elif logged== True:
        update()
        logged= True
    else:
        print(logged)
    return logged


def logout():
    logged= False
    print("You are Succesfully logged out. ")
    return logged
def terminate():
    exit()

def main():
    global logged
    print("Welcome in LNCT")
    response = input('''
        Choose option:
        1. Registration
        2. Login
        3. Profile
        4. Update profile
        5. Logout
        6. Main Menu
        7. Exit

            select option 1/2/3/4/5/6/7: ''')

    if response == '1':
        register()
    elif response == '2':
        logged= login()
    elif response == '3':
        logged= show_profile()
    elif response == '4':
        logged= update_profile()

    elif response == '5':
        logged= logout()
    elif response == '6':
        main()
    elif response == '7':
        terminate()
    else:
        print("Invalid Choice, Please select correct option")
        main()
    return logged
start= True
while start:
    logged= main()
    print(logged)