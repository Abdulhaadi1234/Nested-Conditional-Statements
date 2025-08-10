mc = str(input("Did you have medical cause? "))
a = int(input("enter a attendence "))
if mc == "y":
    print("you are allowed")
else:
    if a>=75:
        print("allowed")
    else:
        print("not allowed")    