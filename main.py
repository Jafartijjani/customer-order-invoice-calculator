
# NORTHHUB BUSINESS — CUSTOMER ORDER & INVOICE CALCULATOR

# Customer and product information
customer_name = "Sarah"
product_name = "Refrigerator"
product_price = 420000
quantity = 2
discount = 40000
amount_paid = 600000

# Invoice calculations
subtotal = product_price * quantity
final_invoice = subtotal - discount
discount_percentage = (discount / subtotal) * 100
outstanding_balance = final_invoice - amount_paid

# Payment status
fully_paid = amount_paid >= final_invoice
owes_money = amount_paid < final_invoice

# Display invoice
print("================================")
print("NORTHHUB BUSINESS — SALES INVOICE")
print("================================")

print("\nCUSTOMER INFORMATION")
print("Customer Name:", customer_name)
print("Product Name:", product_name)
print("Product Price:", product_price)
print("Quantity:", quantity)

print("\nINVOICE CALCULATIONS")
print("Subtotal:", subtotal)
print("Discount:", discount)
print("Final Invoice:", final_invoice)
print("Discount Percentage:", discount_percentage)

print("\nPAYMENT INFORMATION")
print("Amount Paid:", amount_paid)
print("Outstanding Balance:", outstanding_balance)

print("\nPAYMENT STATUS")
print("Fully Paid:", fully_paid)
print("Owes Money:", owes_money)
