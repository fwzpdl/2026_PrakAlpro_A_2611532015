n = int(input("Enter: "))

cash = {}

for i in range(n):
    name, amount = input().split()
    amount = int(amount)

    if name in cash:
        cash[name] += amount
    else:
        cash[name] = amount

print()
for name, total in cash.items():
    print(f"{name}: {total}")

total_cash = sum(cash.values())
print(f"Total cash: {total_cash}")

top_name = ""
top_total = 0

for name, total in cash.items():
    if total > top_total:
        top_name = name
        top_total = total

print(f"Top contributor: {top_name} ({top_total})")
