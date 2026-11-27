

print("===== ELECTRICITY BILL CALCULATOR =====")

name = input("Enter consumer name: ")
units = float(input("Enter electricity units consumed: "))

if units < 0:
    print("Invalid units! Please enter a positive number.")

else:
    if units <= 100:
        energy_charge = units * 3

    elif units <= 200:
        energy_charge = (100 * 3) + ((units - 100) * 5)

    else:
        energy_charge = (100 * 3) + (100 * 5) + ((units - 200) * 7)

    fixed_charge = 50

    total_bill = energy_charge + fixed_charge

    print("\n===== ELECTRICITY BILL =====")
    print("Consumer Name:", name)
    print("Units Consumed:", units)
    print("Energy Charge: ₹", energy_charge)
    print("Fixed Charge: ₹", fixed_charge)
    print("----------------------------")
    print("Total Bill: ₹", total_bill)
