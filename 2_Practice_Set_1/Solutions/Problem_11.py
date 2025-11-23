print("=== Problem 11: Escape Sequence Formatter ===")
n = int(input("Enter number of items: "))

items = []
for i in range(n):
    line = input("Enter item (name qty price): ").split()
    name = line[0]
    qty = int(line[1])
    price = float(line[2])
    total = qty * price
    items.append((name, qty, price, total))

print("ITEM\t\tQTY\tPRICE\tTOTAL")
grand_total = 0
for item in items:
    name, qty, price, total = item
    print(f"{name}\t\t{qty}\t{price:.2f}\t{total:.2f}")
    grand_total += total

print("-----------------------------------")
print(f"GRAND TOTAL:\t\t{grand_total:.2f}")