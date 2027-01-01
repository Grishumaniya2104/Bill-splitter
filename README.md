A simple Python program that splits a bill equally between people and
adds a selected tip percentage.
Project URL
Open and run the Bill Splitter App on
OnlineGDB
Python Code
print("Welcome to the Spliter App!")

while True:

    bill = float(input("Enter total bill amount: ₹"))

    people = int(input("Enter number of people: "))

    tip = int(input("Enter tip precentage (0/5/10/15/20):"))

    if bill > 0 and people > 0 and tip in [0, 5, 10, 15, 20]:

        tip_amount = bill * tip / 100

        total_bill = bill + tip_amount

        each_person = total_bill / people

        print("Tip Amonut:", round(tip_amount, 2))
        print("Total Bill:", round(total_bill, 2))
        print("Each person should pay:", round(each_person, 2))

    else:
        print("Invalid Input! Please try again")

    choice = input("Would you like to calculate another bill? (y/n):")

    if choice.lower() != "y":
        print("Thank you!")
        break
Features
- Takes the total bill amount as input.
- Takes the number of people sharing the bill.
- Allows a tip percentage of 0%, 5%, 10%, 15%, or 20%.
- Calculates the tip amount.
- Calculates the total bill including the tip.
- Calculates the amount each person should pay.
- Allows the user to calculate another bill.
- Displays an invalid-input message when the entered values do not
  meet the conditions.
How to Run
1. Open the OnlineGDB project.
2. Run the Python program.
3. Enter the total bill amount.
4. Enter the number of people.
5. Enter an allowed tip percentage.
6. Check the tip amount, total bill, and each person's share.
7. Enter y to calculate another bill. Enter another response to exit.
Example Calculation
For a bill of ₹1,000 shared by 4 people with a 10% tip:

  Detail               Amount
  Bill amount          ₹1,000
Tip percentage          10%
Tip amount             ₹100
Total bill           ₹1,100
Each person pays       ₹275
Formulas
- Tip amount = Bill amount × Tip percentage ÷ 100
- Total bill = Bill amount + Tip amount
- Each person's share = Total bill ÷ Number of people
Python Concepts Used
- print() and input()
- Variables
- Data types: float and int
- Type conversion
- while loop
- if and else conditions
- Lists and the in operator
- Arithmetic operators
- round() function
- lower() string method
Requirements
- Python 3
Author
Created as a Python learning and practice project.m)
