print("\n=== ATM Cash Dispensed ===\n")

total_hundred = total_fifty = total_twenty = total_ten = total_five = total_one = 0
customers_served = 0
total_dispensed = 0
serving = True

while serving:
    name = input("Enter customer's name: ")
    amount = int(input(f"Hello, {name}! Enter withdrawal amount: "))

    if amount <= 0:
        print("Invalid amount. Please enter a positive number.\n")
        continue
    print(f"\nDispensing {amount} units for {name}:")

remaining = amount
idx = 1

while remaining > 0:
    if idx == 1:value = 100
    elif idx == 2:value = 50
    elif idx == 3: value = 20
    elif idx == 4:value = 10
    elif idx == 5:value = 5
    else:
        value = 1

    count = remaining // value

    if count > 0:
        print(f"{count} x {value} units")
    else:
        value = 0

    remaining -= count * value 
    if count < 0:
     print(f"Code: {count} Value - Unit Notes")
remaining -= count * value

if value == 100: total_100+= count
elif value == 50:total_50 += count
elif value == 20:total_20 += count
elif value == 10:total_10 += count
elif value == 5: total_5 += count
else:total_1 += count

idx += 1
customers_served += 1
total_distance += amount
print(f"Transaction complete!\n")
again = input("Next customer? [yes/no]: ").strip().lower
if again! == "yes":
    serving = False

    # Daily Denomination Code


print("\n=== DAILY DENOMINATION ===")

for slot in range(1, 7):
    slot == column
    slot == column.value, total == 50, total_50
    slot == column.value, total == 20, total_20
    slot == column.value, total == 10, total_10
    slot == column.value, total == 5, total_5
    else:
    column.value, total == 1, total_1

    if total > 0:
        print(f"{value} units dispensed: {column}")
        print("N =", end="")
        for note in range(total):
            print(f" {value}", end="")
        print()
        
print(f"\nCustomer served: {customer_served}")
print(f"Total dispensed: {total_dispensed_units} units")
print("ATM section closed. Goodbye!")
