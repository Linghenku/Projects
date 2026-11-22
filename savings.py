import os
os.system("cls")
ingresos = 0
renta = 0
despensa = 0
transporte = 0
servicios = 0
otros_gastos = 0
days = 0
porcentaje = 0
montly_allow = 0
montly_savings = 0
daily_allow = 0
daily_savings = 0
monthly_spending_allow = 0


print("Welcome to your personal savings calculator!")
print("This program will help you organize your monthly budget.")

input("Press Enter to continue...")

ingresos = float(input('Enter your monthly income:: '))
renta = float(input('Enter your monthly rent:  '))
despensa = float(input('Enter your monthly grocery expenses: '))
transporte = float(input('Enter your monthly transportation expenses: '))
servicios = float(input('Enter your monthly utility expenses: '))
otros_gastos = float(input('Enter any other monthly expenses: '))
porcentaje = float(input('What percentage of your remaining money would you like to save? '))
days = int(input('How many days are in this month? '))

if days > 0:
    total_gastos = renta + despensa + transporte + servicios + otros_gastos
    montly_allow = ingresos - total_gastos
    montly_savings = montly_allow * (porcentaje / 100)
    monthly_spending_allow = monthly_allow - monthly_savings
    daily_savings = montly_savings / days
    daily_allow = (montly_allow - montly_savings) / days
    print(f'Tu ingreso mensual: ${ingresos:.2f}')
    print(f'Tienes gastos mensuales de: {total_gastos:.2f}')
    print(f'Si tu porcentaje de ahorro es de {porcentaje:.2f}%')
    print(f'Entonces tus ahorros mensuales serian {montly_savings:.2f}, con un estimado diario {daily_savings:.2f}')
    print(f'Permitiendote un gasto mensual {monthly_spending_allow:.2f}, con un estimado diario {daily_allow:.2f}')
else:
    print("Invalid number of days. Please enter a number greater than 0.")


input("Press Enter to exit the program...")