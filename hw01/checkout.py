totalsum=0
totalpay=0
items=[]
while True:
    data=input()
    if data=="":
        break
    name, price, quantity=data.split()
    price=int(price)
    quantity=int(quantity)
    subtotal=price*quantity
    items.append((name, price, quantity, subtotal))
    if subtotal>=10000 and subtotal<30000: 
        sale=5
    elif subtotal>=30000:
        sale=10
    else:
        sale=0
    pay=subtotal-subtotal*sale/100
    totalpay=totalpay+pay
    totalsum=totalsum+subtotal
for name, price,quantity, subtotal in items:
    print(f"{name}: {price:.2f} x {quantity}={subtotal:.2f}")
print("---------------------------")
print(f"Итого:      {totalsum:.2f}")    
print(f"Скидка:     {sale}%")
print(f"К Оплате:   {totalpay:.2f}")