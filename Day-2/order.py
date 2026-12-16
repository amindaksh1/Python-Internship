name=input("Enter your name: ")
city=input("Enter your city: ")
pincode=input("Enter your pincode: ")
product="Cotton T-Shirt"
price=499.0
quantity=2
is_express=False
total=price * quantity
print("="*40)
print("PyKart Order Summary")
print("="*40)
print("Customer :", name)
print("City     :", city)
print("Pincode  :", pincode)
print("Product  :", product)
print("Price    :", price)
print("Quantity :", quantity)
print("Express  :", is_express)
print("Total    :", total)
print("="*40)
print("Type of pincode:", type(pincode))
print("Type of total  :", type(total))

