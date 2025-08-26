'''
1) Crear un programa que imprima por pantalla el mensaje: “Hola Mundo!”.
print("Hola Mundo")

2) Crear un programa que pida al usuario su nombre e imprima por pantalla un saludo usando el nombre ingresado. Por ejemplo: si el usuario 
 ingresa “Marcos”, el programa debe imprimir por pantalla “Hola Marcos!”. Consejo: esto será más sencillo si utilizas print(f…) para realizar la impresión por pantalla.

nombre = input("Ingrese su nombre por favor: ")
print (f"Hola {nombre}")

3) Crear un programa que pida al usuario su nombre, apellido, edad y lugar de residencia e imprima por pantalla una oración con los datos ingresados. Por ejemplo: si el usuario ingresa “Marcos”, “Pérez”, “30” y “Argentina”,
el programa debe imprimir “Soy Marcos Pérez, tengo 30 años y vivo en Argentina”. Consejo: esto será más sencillo si utilizas print(f…) para realizar la impresión por pantalla.

nombre = input("Ingrese su nombre: ")
apellido = input("Ingrese su apellido: ")
edad = int(input("Ingrse su edad: "))
paisDeOrigen = input("Ingrese su país de origen: ")

print(f"Hola! Soy {nombre} {apellido}, tengo {edad} y soy originario de la {paisDeOrigen}")

4) Crear un programa que pida al usuario el radio de un círculo e imprima por pantalla su área y su perímetro.

pi = 3.14
radio = int(input("Ingrese el radio de su círculo: "))

perimetro = 2 * pi * radio

area = pi * radio**2

print(f"El perimetro de su circulo es: {perimetro} y el área {area}") 





9) Crear un programa que pida al usuario una temperatura en grados Celsius e imprima por pantalla su equivalente en grados Fahrenheit. Tener en cuenta la siguiente equivalencia:
𝑇𝑒𝑚𝑝𝑒𝑟𝑎𝑡𝑢𝑟𝑎 𝑒𝑛 𝐹𝑎ℎ𝑟𝑒𝑛ℎ𝑒𝑖𝑡 =95.𝑇𝑒𝑚𝑝𝑒𝑟𝑎𝑡𝑢𝑟𝑎 𝑒𝑛 𝐶𝑒𝑙𝑠𝑖𝑢𝑠 + 32
10) Crear un programa que pida al usuario 3 números e imprima por pantalla el promedio de dichos números. 2


#5) Crear un programa que pida al usuario una cantidad de segundos e imprima por pantalla a cuántas horas equivale. (Version mía sin Chatgpt)

segundos = int(input("Ingrese los segundos a convertir en horas: "))

horaTotal = segundos / 3600

print(f"Sus segundos equivalen a {horaTotal} hs")

#Version con chatgpt
segundos = int(input("Ingrese los segundos a convertir en horas: "))

horas = segundos // 3600             # división entera
minutos = (segundos % 3600) // 60    # resto en minutos

print(f"Sus segundos equivalen a {horas} hs y {minutos} min")



6) Crear un programa que pida al usuario un número e imprima por pantalla la tabla de multiplicar de dicho número.

multiplo = int(input("Ingrese el número que desea conocer su tabla: "))

for i in range(1, 11):
    print(f"{multiplo} x {i} = {multiplo * i}")



7) Crear un programa que pida al usuario dos números enteros distintos del 0 y muestre por pantalla el resultado de sumarlos, dividirlos, multiplicarlos y restarlos.

numeroUno = int(input("Ingrese un número: "))
numeroDos = int(input("Ingrese otro número: "))

if (numeroUno > 0) and (numeroDos > 0):
    suma = numeroUno + numeroDos
    resta = numeroUno - numeroDos
    division = numeroUno // numeroDos
    multiplicacion = numeroUno * numeroDos

    print(f"Los resultados obtenidos son: Suma:{suma},Resta: {resta}, Division: {division} y Multiplicación: {multiplicacion}") 

else:
    print("Debe ingresar números distintos a 0 y positivos")



8) Crear un programa que pida al usuario su altura y su peso e imprima por pantalla su índice de masa corporal. 
Tener en cuenta que el índice de masa corporal se calcula del siguiente modo:
𝐼𝑀𝐶 = 𝑝𝑒𝑠𝑜 𝑒𝑛 𝑘𝑔(𝑎𝑙𝑡𝑢𝑟𝑎 𝑒𝑛 𝑚)2

altura = float(input("Ingrese su altura por favor, en metros: "))
peso = float(input("Ingrese su peso por favor, en kg: "))

IMC = peso / (altura)**2

print(f"Su IMC es: {IMC}")

'''
