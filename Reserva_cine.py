base_price = 15
age = 21
seat_type = 'Gold'
show_time = 'Evening'
is_member = True
is_weekend = False
discount = 0
extra_charges = 0
service_charge = 0

if age >= 17:
    print('User is eligible to book a ticket.')

if age >= 21:
    print('User is eligible for evening shows.')
else:
    print('User is not eligible for Evening shows')

if is_member:
    discount = 3
    print('User qualifies for membership discount')
else:
    print('User does not qualify for membership discount.')
print('Discount:', discount)

if is_weekend or show_time == 'Evening':
    extra_charges = 2
    print('Extra charges will be applied')
else:
    print('No extra charges will be applied')
print('Extra Charges:', extra_charges)

if age >= 21 or age >= 18 and (show_time != 'Evening' or is_member):
    print('Ticket booking condition satisfied')
    service_charge = 0
    if seat_type == 'Premium':
        service_charge = 5
    elif seat_type == 'Gold':
        service_charge = 3
    else:
        service_charge = 1
else:
    print('Ticket booking condition not satisfied')

total_price = base_price + extra_charges + service_charge - discount
print('Total Price:', total_price)

