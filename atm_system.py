import json
import os


if os.path.exists('data1.json'):
    data1 =    {
        "pin": 1234,
        "name": "Rimsha",
        "balance": 100000,
        "transaction": []
        }
    
    with open('data1.json', "w") as f:
        json.dump(data1 , f, indent=4)

while True:
    with open('data1.json', "r") as f:
        json.load(f)

    print("Welcome to ATM")
    pin = int(input("Enter your pin: "))
    
    if pin == data1['pin']:

        print(f"Welcome,{data1['name']}")

        while True:
            print("\n1.Deposit")
            print("2.Withdrawal")
            print("3.Balance check")
            print("4.Transaction history")
            print("5.Exit\n")

            choice = input("Enter your choice: ")

            if choice=="1":
                    dep_amount = float(input("Enter the amount you want to deposit: "))
                    data1['balance'] += dep_amount
                    data1['transaction'].append({"Type": "deposit" , "amount": dep_amount})

                    with open("data1.json", "w") as f:
                        json.dump(data1 , f, indent=4)
                    print("Deposit done")

            elif choice=="2":
                    w_amount = float(input("Enter the amount you want to withdraw: "))
                    if w_amount <= data1['balance']:
                        data1['balance'] -= w_amount
                        data1['transaction'].append({"Type": "withdrawal" , "amount": w_amount})

                        with open("data1.json", "w") as f:
                            json.dump(data1 , f, indent=4)
                        print("Withdrawal done")

                    else:
                        print("Insufficient balance!")

            elif choice == "3":
                print(f"Balance: {data1['balance']}")
                data1['transaction'].append({"Type": "Balance check" , "amount": data1['balance']})
                with open("data1.json", "w") as f:
                    json.dump(data1 , f, indent=4)

            elif choice =="4":
                if not data1['transaction']:
                    print("No transaction yet!")
                else:
                    print("Transactions:\n")
                    i = 1
                    for data in data1['transaction']:
                        print(f"{str(i)}. {data['Type']} - ${data['amount']}")
                        i += 1

            elif choice == "5":
                print("Thank you for visiting ATM")
                break

            else:
                print("Invalid choice!")
    else:
        print("Wrong pin!")