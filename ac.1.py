try:
    number=int(input("enter a number: "))
    print("the number enterde is", number)

except ValueError as ex:
    print("exception:", ex)