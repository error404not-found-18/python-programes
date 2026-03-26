#username=str(input("enter the username:"))
#password=str(input("enter the password:"))
#if username=="NCET" and password=="NGI@123":
 #   print("verified login")
#else:
 #   print("invalid login")

num = int(input('Enter a number: '))

if num % 3 == 0 and num % 5 == 0:
    print('Number divisible by 3 and 5')
elif num % 3 == 0:
    print('Number divisible by 3')
elif num % 5 == 0:
    print('Number divisible by 5')
else:
    print('Not divisible by 3 or 5')
