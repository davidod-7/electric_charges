# Electric Charges

hours_used = int(input("Enter the KW hours used: "))

if hours_used <= 1000:
    amount_owed = hours_used * 0.07633
else:
    amount_owed = (1000 * 0.07633) + ((hours_used - 1000) * 0.09259)

print("Amount owed is $" + str(amount_owed))