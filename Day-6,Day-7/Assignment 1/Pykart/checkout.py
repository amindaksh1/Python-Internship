def show_checkout():
 print("="*40)
print("PyKart Checkout!")
print("1. Cash on Delivery")
print("2. UPI Payment")
print("3. Cancel Order")
choice = input("Select your payment method: ")
if choice == "1":
 print("Cash on Delivery selected!")
 print("Payment ka tension delivery wale bhaiya ko de do!")
else:
    if choice == "2":
      print("UPI Payment selected!")
      print("Bas payment karo, shopping ka maza lo!")
    else:
         print("Order Cancelled!")
         print("Koi baat nahi, paise bachana bhi ek kala hai!")
        