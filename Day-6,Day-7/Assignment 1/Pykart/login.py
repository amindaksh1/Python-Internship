def login():
 print("="*40)
print("Welcome to the Pykart!")
userEmail = input("Enter your email:")
userpassword = input("Enter your password:")
if userEmail == "amindaksh1@gmail.com" and userpassword == "Daksh777":
    print("Login successful!")
    print("Swagat hai aapka!")
else:
    print("Login failed!")
    print("Lagta hai Spassword ya email ne aapko dhokha de diya!")