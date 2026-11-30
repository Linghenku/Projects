email = 'alice.johnson@company.com'
print(f'Email: {email}')

#se busca la posicion de un caracter en este caso @
at_position = email.find('@')
print(f'Position of @: {at_position}')

#sirve para extraer informacion, en este caso nombre de usuario(conocido slicing)
username = email[:at_position]
print(f'Username: {username}')

#aqui se verifica si existe una subcadena(texto) en la variable (devuelve true o false)
has_at = '@' in email
print(f'Has @ symbol: {has_at}')
has_com = '.com' in email
print(f'Has .com: {has_com}')

#se puede imprimir nombre o informacion con espacios y comillas
messy_name = '  sARaH dAVis  '
print(f"Original name: '{messy_name}'")

#con esto se ponen las primeras letras de cada palabra en mayusculas
clean_name = messy_name.title()
print(clean_name)

#se puede ordenar informacion, borrando espacios al principio y al final de cada oracion o algun texto
#se puede usar la misma funcion de antes juntas
clean_name = messy_name.strip().title()
print(f"Cleaned name: '{clean_name}'")

#con esta funcion los caracteres en mayusculas se hacen minusculas
messy_email = '  SARAH.DAVIS@COMPANY.COM  '
clean_email = messy_email.strip().lower()
print(f"Original email: '{messy_email}'")
print(f"Cleaned email: '{clean_email}'")

#con esta funcion los caracteres en minusculas se hacen mayusculas
name_badge = clean_email.upper()
print(f'Name badge: {name_badge}')

#se continua la actividad usando lo antes visto
at_pos = clean_email.find('@')
email_user = clean_email[:at_pos]
print('Email: ', clean_email)
print('Username: ', email_user)
#se pueden usar ambas arriba o abajo, hacen lo mismo
print(f'Email: {clean_email}')
print(f'Username: {email_user}')

#se aprende a usar el remplazo en una cadena string
display_name = email_user.replace('.', ' ').title()
print(f'Display name: {display_name}')

#con el metodo .replace se usa para eliminar caracteres no deseados
phone = '123-456-7890'
phone_clean = phone.replace('-', '')
print('Phone with dashes:', phone)
print('Phone without dashes:', phone_clean)

#la metodo .split ayuda para dividir una cadena en una lista de subcadenas en cada aparición de separator
full_address = '123 Main Street, Springfield, IL'
address_parts = full_address.split(', ')
print(f'Address parts: {address_parts}')

#El método .join(list) es el opuesto de .split(). Une una lista de cadenas en una sola cadena usando un separador. 
rejoined = ' | '.join(address_parts)
print(f'Rejoined: {rejoined}')

#comprobar cómo empieza una cadena, Devuelve True si la cadena comienza con un prefijo dado;
employee_code = 'EMP-2024-SD'
starts_with_emp = employee_code.startswith('EMP')

# podrías necesitar verificar cómo termina una cadena. Devuelve True si la cadena termina con el sufijo dado 
ends_with_com = clean_email.endswith('.com')

#solo se imprime una ligera presentacion del empleado
print(f'Code: {employee_code}')
print(f'Starts with EMP: {starts_with_emp}')
print(f'Clean email: {clean_email}')
print(f'Ends with .com: {ends_with_com}')

#devuelve el número de ocurrencias no superpuestas de una subcadena en una cadena.
dot_count = clean_email.count('.')
dash_count = employee_code.count('-')
print('Dots in email:', dot_count)
print('Dashes in code:', dash_count)
