price=float(input("Product price (Rs.): "))
quantity=int(input("Quantity: "))
coupon=input("Coupon code (press Enter to skip): ").strip().upper()
subtotal=price * quantity
discount=0
if coupon == "NEW10" and subtotal >= 500:
    discount=subtotal * 0.10
    print("Coupon applied: 10% off.")
else:
    if coupon == "NEW10":
        print("NEW10 needs an order of Rs. 500 or more.")
after_discount = subtotal - discount
if after_discount >= 499:
    delivery = 0
else:
    delivery=40
free_gifts=quantity // 3
to_pay = round(after_discount + delivery, 2)
print("="*40)
print("Subtotal: Rs.", subtotal)
print("Discount: Rs.", discount)
print("Delivery: Rs.", delivery)
print("Free gifts:", free_gifts)
print("To pay: Rs.", to_pay)
