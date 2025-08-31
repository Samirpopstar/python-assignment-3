x=int(input("enter the number:"))

if x>0 and x%2==0:
    print("The number is a positive even number.")
elif x>0 and x%2!=0:
    print("The number is a positive odd number.")
elif x<0 and x%2==0:
    print("The number is a negative even number.")
elif x<0 and x%2!=0:
    print("The number is a negative odd number.")
else:
    print("The number is zero.")