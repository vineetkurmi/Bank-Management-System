import json
import random
import string
from pathlib import Path

class Bank:
    database = "database.json"
    data = []

    if Path(database).exists():
        with open(database) as fs:
            data = json.loads(fs.read())

    @classmethod
    def __update(cls):
        with open(cls.database,'w') as fs:
            fs.write(json.dumps(cls.data))

    @classmethod
    def __accountgenerate(cls):
        alpha = random.choices(string.ascii_letters,k = 8)
        num = random.choices(string.digits,k = 4)

        acc = alpha + num
        random.shuffle(acc)
        return "".join(acc)


    def create_user(self):
        info = {
            "name":input("User name : "),
            "age":int(input("User age : ")),
            "Email":input("User Email : " ),
            "mobile":input("User Mobile no. : "),
            "Account no.": Bank.__accountgenerate(),
            "pin":int(input("Create your pin : ")),
            "balance":0
        }

        if info['age'] < 12 or len(str(info['pin'])) != 4:
            print("Error ! Account can't be created.")

        else:
            Bank.data.append(info)
            Bank.__update()
            print("Account created successfully")

    def deposit_money(self):
        acc_no = input("Enter your account number : ")
        pin = int(input("Enter your pin : "))

        userdata = [i for i in Bank.data if i['Account no.'] == acc_no and i['pin'] == pin]

        if userdata == False:
            print("Sorry! Given data doesn't exist!")
        
        else:
            amount = int(input("Amount : "))
            userdata[0]['balance'] += amount
            bank.__update()
            print("Deposited Successfully !!")

    def withdraw_money(self):
        acc_no = input("Enter your account number : ")
        pin = int(input("Enter your pin : "))

        userdata = [i for i in Bank.data if i['Account no.'] == acc_no and i['pin'] == pin]

        if userdata == False:
            print("Sorry! Given data doesn't exist!")

        else:
            amount = int(input("Amount : "))
            if amount > userdata[0]['balance']:
                print('Insufficient Balance !!')
            else:
                userdata[0]['balance'] -= amount
                bank.__update()
                print("Withdraw successfull")

    def show_details(self):
        acc_no = input("Enter your account number : ")
        pin = int(input("Enter your pin : "))

        userdata = [i for i in Bank.data if i['Account no.'] == acc_no and i['pin'] == pin]

        if not userdata:
            print("Sorry! Given data doesn't exist!")

        else:
            for i in userdata[0]:
                print(f'{i} - {userdata[0][i]}')

    def update_details(self):
        acc_no = input("Enter your account number : ")
        pin = int(input("Enter your pin : "))

        userdata = [i for i in Bank.data if i['Account no.'] == acc_no and i['pin'] == pin]

        if userdata == False:
            print("Sorry! Given data doesn't exist!")

        else:
            print("You can't change your Bank Balance , Account no. and Age!")

        newdata = {
            "name" : input("Enter new user name : "),
            "Email" : input("Enter new email : "),
            "pin" : int(input("Enter new pin"))
        }

        if newdata['name'] == "":
            newdata['nmae'] = userdata[0]['name']
        
        if newdata['Email'] == "":
            newdata['Email'] = userdata[0]['Email']

        if newdata['pin'] == "":
            newdata['pin'] = str(userdata[0]['pin'])

        for i in userdata[0]:
            if i in newdata and i != "pin":
                userdata[0][i] = newdata[i]
            
            if i == "pin":
                userdata[0][i] = int(newdata[i])

        Bank.__update()

    def delete_account(self):
        acc_no = input("Enter your account number : ")
        pin = int(input("Enter your pin : "))

        userdata = [i for i in Bank.data if i['Account no.'] == acc_no and i['pin'] == pin]

        if userdata == False:
            print("Sorry! Given data doesn't exist!")

        else:
            print("Are you sure you want to delete!")
            check = input("Press y (yes) or n (no) : ")
            if check == "y":
                index = Bank.data.index(userdata[0])
                Bank.data.pop(index)

                Bank.__update()
                print("Account deleted")



bank = Bank()

while True:

    print("Press 1 for creating an account")
    print("Press 2 for depositing money")
    print("Press 3 for withdrawing money")
    print("Press 4 for details of a user")
    print("Press 5 for updating users details")
    print("Press 6 for deleting user")

    res = int(input("Tell your response : "))

    if res == 1:
        bank.create_user()

    elif res == 2:
        bank.deposit_money()

    elif res == 3:
        bank.withdraw_money()

    elif res == 4:
        bank.show_details()

    elif res == 5:
        bank.update_details()

    elif res == 6:
        bank.delete_account()

    elif res == 0:
        break

    else:
        print("Invalid Input! Try Again!!")