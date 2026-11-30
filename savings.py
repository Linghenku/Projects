import os
import time
os.system("cls")
username = os.getenv("USERNAME")
ingresos = 0
renta = 0
despensa = 0
transporte = 0
servicios = 0
otros_gastos = 0
days = 0
porcentaje = 0
monthly_allow = 0
monthly_savings = 0
daily_allow = 0
daily_savings = 0
monthly_spending_allow = 0
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
CYAN = "\033[96m"
RESET = "\033[0m"

print(BLUE + '************     PERSONAL SAVINGS CALCULATOR     ************')


print(GREEN + '=' * 70)
print(BLUE + "Welcome to your personal savings calculator!")
time.sleep(2)
print(BLUE + "Preparing your monthly budget...")
time.sleep(2)
print(GREEN + '=' * 70)
time.sleep(2)
print(RED + "Let's get started!\n")
time.sleep(2)

print('Welcome', username)

ingresos = float(input(YELLOW + '\nEnter your monthly income: '))
renta = float(input('\nEnter your monthly rent: '))
despensa = float(input('\nEnter your monthly grocery expenses: '))
transporte = float(input('\nEnter your monthly transportation expenses: '))
servicios = float(input('\nEnter your monthly utility expenses: '))
otros_gastos = float(input('\nEnter any other monthly expenses: '))
porcentaje = float(input('\nWhat percentage of your remaining money would you like to save? '))
days = int(input('\nHow many days are in this month? '))

if days > 0:
    total_gastos = renta + despensa + transporte + servicios + otros_gastos
    monthly_allow = ingresos - total_gastos
    monthly_savings = monthly_allow * (porcentaje / 100)
    monthly_spending_allow = monthly_allow - monthly_savings
    daily_savings = monthly_savings / days
    daily_allow = (monthly_allow - monthly_savings) / days
    print(f'Tu ingreso mensual: ${ingresos:.2f}')
    print(f'Tienes gastos mensuales de: {total_gastos:.2f}')
    print(f'Si tu porcentaje de ahorro es de {porcentaje:.2f}%')
    print(GREEN + f'Entonces tus ahorros mensuales serian {monthly_savings:.2f}, con un estimado diario {daily_savings:.2f}')
    print(f'Permitiendote un gasto mensual {monthly_spending_allow:.2f}, con un estimado diario {daily_allow:.2f}')
else:
    print("Invalid number of days. Please enter a number greater than 0.")

input("Press Enter to exit the program...")
