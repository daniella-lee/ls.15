try:
    num1=int(input("enter the first number: "))
    num2=int(input("enter the number: "))
    result=num1/num2
    print("Result is", result)
except ZeroDivisionError:
    print("pls enter valid whole numbers!!")
except ValueError:
    print("pls enter valid whole numbers!!")
except:
    print("wrong input;;")
else:
    print("no exceptions")
finally:
    print("this will execute no matter what!!!!!")