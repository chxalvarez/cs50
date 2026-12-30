balance=int("0")
amountdue=int("50")
while True:

    amountdue -= balance

    if amountdue > 0:

        print(f"Amount Due: {amountdue}")
        slot=int(input("Insert coin:"))
        if slot == 10 or slot== 25 or slot == 5:
            amountdue -= slot
        else:
             continue

    else:
        break
if amountdue == 0:
    print(f"Change Owed: {amountdue}")
else:
    print(f"Change Owed: {amountdue*-1}")