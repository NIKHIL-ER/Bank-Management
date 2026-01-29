import json
import random
import string
from pathlib import Path

class Bank:


    database = 'INFO.json'
    data = []

    try:
        if Path(database).exists():
            with open(database) as fs:
                data = json.loads(fs.read())
        else:
            print('No such file')
    except Exception as e:
        print(f"an Exception Occurred as {e}")


    @classmethod
    def __Update(cls):
        with open(cls.database,'w') as f:
            f.write(json.dumps(Bank.data))


    @classmethod
    def __Acc(cls):
        alpha = random.choices(string.ascii_letters,k=3)
        num = random.choices(string.digits,k=3)
        spl = random.choices("@")
        id = spl+alpha+num
        return "".join(id)


    @classmethod
    def Create(cls):
        data =  {
           "Name" : input("Enter your name : "),
            "Age" : int(input("Tell your age : ")),
            "Email" : input("Tell your email : "),
            "Pin" : int(input("Enter your 4 digit pin : ")),
            "Account_Number" : Bank.__Acc(),
            "Balance" : 0
        }

        if data['Age'] < 18 or len(str(data['Pin'])) != 4:
            print("Sorry, You cannot Create a Bank Account")
        else:
            print(f"Account has Been Created \n")
            for i in data:
                print(f"{i} : {data[i]}")
            print("Note Down Your Account Number")
            Bank.data.append(data)
            Bank.__Update()


    @classmethod
    def Deposit(cls):
        acc = input("Enter your Account Number : ")
        pin = input("Enter your 4 digit pin : ")

        userdata = [i for i in Bank.data if i["Account_Number"] == acc or i["Pin"] == pin]
        if userdata == False:
            print("Sorry, your credential has not matched")
        else:
            print(f"Your Current Balance is {userdata[0]["Balance"]}")
            bal = int(input("Enter Amount : "))
            if bal < 0 or bal > 10000:
                print("Sorry, The Amount must be between 0 and 10000")
            else:
                userdata[0]["Balance"] +=bal
                print(f"Deposite Successfully, Your Available Balance is {userdata[0]['Balance']}")
        Bank.__Update()



    @classmethod
    def Withdrawal(cls):
        acc = input("Enter your Account Number : ")
        pin = input("Enter your 4 digit pin : ")

        userdata = [i for i in Bank.data if i["Account_Number"] == acc or i["Pin"] == pin]
        if userdata == False:
            print("Sorry, your credential has not matched")
        else:
            print(f"Your Current Balance is {userdata[0]["Balance"]}")
            bal = int(input("Enter Amount : "))
            if bal < 0 :
                print("Sorry, The Amount must be greater than 0")
            else:
                if userdata[0]["Balance"] < bal:
                    print("Sorry, Your Balance is Insufficient")
                else:
                    userdata[0]["Balance"] -=bal
                    print(f"{bal} Withdrawal Successfully, Your Available Balance is {userdata[0]['Balance']}")
        Bank.__Update()


    @classmethod
    def view(cls):
        acc = input("Enter your Account Number : ")
        pin = input ("Enter your 4 digit pin : ")
        userdata = [i for i in Bank.data if i["Account_Number"] == acc or i ["Pin"] == pin]
        if userdata == False:
            print("Sorry, your credential has not matched")
        else:
            print(f"your Credential \n  Name = {userdata[0]["Name"]} \n  Email = {userdata[0]["Email"]}")
            press = int(input("Please Confirm Your Credential, Press 1 for Yes or 0 for No : "))
            print("Your Information is - ")
            if press == 1:
                for i in userdata[0]:
                    print(f"{i} : {userdata[0][i]}")
            else:
                print("Sorry, Your Credential has not matched")



    @classmethod
    def update(cls):
        acc = input("Enter your Account Number : ")
        pin = input("Enter your 4 digit pin : ")
        userdata = [i for i in Bank.data if i["Account_Number"] == acc or i["Pin"] == pin]
        if userdata == False:
            print("Sorry, your credential has not matched")
        else:
            print("Your Cannot change Age, Account Number, Balance")
            print(f"Fill the detail for change or leave it if no change - ")
            info = {
                "Name" : input("Enter your Updated name : "),
                "Email" : input("Enter your Updates email : "),
                "Pin" : int(input ("Enter your 4 digit Update pin : "))
            }
            if info["Name"] == "":
                info["Name"] = userdata[0]["Name"]
            if info["Email"] == "":
                 info["Email"] = userdata[0]["Email"]
            if info["Pin"] == "":
                info["Pin"] = userdata[0]["Pin"]

            info["Age"] = userdata[0]["Age"]
            info["Account_Number"] = userdata[0]["Account_Number"]
            info["Balance"] = userdata[0]["Balance"]


            if type(info["Pin"]) == str:
                info["Pin"] = int(info["Pin"])

            for i in info:
                if info[i] == userdata[0][i]:
                    continue
                else:
                    userdata[0][i] = info[i]

        Bank.__Update()


    @classmethod
    def Delete(cls):
        acc = input("Enter your Account Number : ")
        pin = input("Enter your 4 digit pin : ")
        userdata = [i for i in Bank.data if i["Account_Number"] == acc or i["Pin"] == pin]
        if userdata == False:
            print("Sorry, your credential has not matched")
        else:
            check = print("Press Y if you actually want to detele the account or press 0")
            if check == "N" or check == "n":
                print("Byepassed")
            else:
                index = Bank.data.index(userdata[0])
                Bank.data.pop(index)
                print("Deletion Successful")
                Bank.__Update()





print("---------- Welcome To Bank ----------\n")
print("Press 1 for Opening Account")
print("Press 2 for Deposition the Money")
print("Press 3 for Withdraw the Money")
print("Press 4 for View Detail")
print("Press 5 for Updating the Detail")
print("Press 6 for Deleting the Account\n")
check = int(input("Enter your Response :  "))



if check == 1:
    Bank.Create()
elif check == 2:
    Bank.Deposit()
elif check == 3:
    Bank.Withdrawal()
elif check == 4:
    Bank.view()
elif check == 5:
    Bank.update()
elif check == 6:
    Bank.Delete()


