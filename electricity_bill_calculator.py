def calculate_bill(units):

    if units <= 100:
        bill = units * 5
    elif units <= 200:
        bill = units * 7
    else:
        bill = units * 9

    return bill


while True:

    units = int(input("Enter electricity units: "))

    total_bill = calculate_bill(units)

    print("Electricity Bill = ₹", total_bill)

    choice = input("Do you want to calculate another bill? (yes/no): ")

    if choice == "no":
        print("Thank you!")
        print("SEE U SOONNN")
        break