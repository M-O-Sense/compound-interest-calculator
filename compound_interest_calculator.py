while True:
    try:
        principal = float(input("Principal: "))
        if principal <= 0:
            print("Principal must be a positive number")
            continue
        break
    except ValueError:
        print("Please enter a valid number")

while True:
    try:
        rate = float(input("Interest Rate (do not enter %): "))
        if rate <= 0:
            print("Rate must be a positive number")
            continue
        break
    except ValueError:
        print("Please enter a valid number")

while True:
    try:
        years = int(input("Years: "))
        if years <= 0:
            print("Years must be a positive number")
            continue
        break
    except ValueError:
        print("Please enter a valid number")

while True:
    try:
        frequency = int(input("Compounding Frequency (1=Annually, 4=Quarterly, 12=Monthly): "))
        if frequency not in (1, 4, 12):
            print("Please enter 1, 4 or 12")
            continue
        break
    except ValueError:
        print("Please enter a valid number")

balance = principal
total_interest = 0

print(f"{'Year':<6} {'Balance':>12} {'Interest':>12}")
print("-" * 32)

for year in range(1, years + 1):
    interest_earned = balance * ((1 + rate / (100 * frequency)) ** frequency - 1)
    balance += interest_earned
    total_interest += interest_earned
    print(f"{year:<6} {balance:>12,.2f} {interest_earned:>12,.2f}")

print(f"After {years} years\n"
      f"The total balance is: {balance:,.2f}\n"
      f"The total interest earned is: {total_interest:,.2f}")