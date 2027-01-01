print("Welcome to the Spliter App!")

while True:

    bill = float(input("Enter total bill amount: ₹"))

    people=int(input("Enter number of people: "))

    tip=int(input("Enter tip precentage (0/5/10/15/20):"))

    if bill > 0 and people > 0 and tip in [0, 5, 10, 15, 20]:

        tip_amount = bill * tip / 100

        total_bill = bill + tip_amount

        each_person = total_bill / people

        print("Tip Amonut:",round(tip_amount,2))
        print("Total Bill:", round(total_bill,2))
        print("Each person should pay:",round(each_person,2))

    else:
        print("Invalid Input! Please try again")

    choice = input("Would you like to calculate another bill? (y/n):")

    if choice.lower() != "y":
        print("Thank you!")
        break
    







