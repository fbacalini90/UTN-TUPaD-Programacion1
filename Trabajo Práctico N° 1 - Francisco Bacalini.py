#Ejercicio 1
print("Hola Mundo!")

#Ejercicio 2
nombre = input("Ingresá tu nombre: ")
print ("Hola,", nombre)

#Ejercicio 3
nombre = input("Ingresá tu nombre: ")
apellido = input("Ingresá tu apellido: ")
edad = input("¿Cuál es tu edad? ")
lugar = input("¿De dónde sos? ")
print(f"Hola, me llamo {nombre} {apellido}, tengo {edad} años y vivo en {lugar}")

#Ejercicio 4
import math
print("Calcule el perímetro y superficie de un círculo")
radio = float(input("Ingrese el radio del círculo en cm: "))
perimetro = 2 * math.pi * radio
area = math.pi * (radio * radio)
print(f"El perímetro del círculo es de {perimetro} cm. La superficie del círculo es de {area} cm²")

#Ejercicio 5
import math
print("Convertidor de segundos a horas")
seg = float(input("Ingrese la cantidad de segundos: "))
horas = seg / 3600
print(f"{seg} segundos equivalen a {horas} hora/s.")

#Ejercicio 6
import math
print("Realice la tabla de multiplicar del número que desee")
num = int(input("Ingrese el número cuya tabla desee conocer: "))
r0 = num * 0
r1 = num * 1
r2 = num * 2
r3 = num * 3
r4 = num * 4
r5 = num * 5
r6 = num * 6
r7 = num * 7
r8 = num * 8
r9 = num * 9
r10 = num * 10
print(f"{num} x 0 = ",r0)
print(f"{num} x 1 = ",r1)
print(f"{num} x 2 = ",r2)
print(f"{num} x 3 = ",r3)
print(f"{num} x 4 = ",r4)
print(f"{num} x 5 = ",r5)
print(f"{num} x 6 = ",r6)
print(f"{num} x 7 = ",r7)
print(f"{num} x 8 = ",r8)
print(f"{num} x 9 = ",r9)
print(f"{num} x 10 = ",r10)

#Ejercicio 7
import math
print("Realice la suma, resta, multiplicación y división de dos números a elección")
num1 = int(input("Ingrese un número entero distinto de 0: "))
num2 = int(input("Ingrese otro número entero distinto de 0: "))
suma = num1 + num2
resta = num1 - num2
mult = num1 * num2
div = num1 / num2
print(f"El resultado de la suma es: ",suma)
print(f"El resultado de la resta es: ",resta)
print(f"El resultado de la muliplicación es: ",mult)
print(f"El resultado de la división es: ",div)

#Ejercicio 8
import math
print("Calculadora de Índice de Masa Corporal (IMC)")
peso = float(input("Ingrese su peso en kg (ej.: 83.5): "))
altura = float(input("Ingrese su altura en metros (ej.: 1.88): "))
imc = peso / altura ** 2
print(f"Su Índice de Masa Corporal es: ",imc)

#Ejercicio 9
import math
print("Convertidor de temperatura en grados Celsius (°C) a Fahrenheit (°F)")
celsius = float(input("Ingrese su la temperatura en grados Celsius (°C) (ej.: 24.5): "))
fahr = celsius * 1.8 + 32
print(f"{celsius} °C equivalen a {fahr} °F.")

#Ejercicio 10
import math
print("Calcule el promedio entre tres números enteros")
n1 = int(input("Ingrese el primer número: "))
n2 = int(input("Ingrese el segundo número: "))
n3 = int(input("Ingrese el tercer número: "))
prom = (n1 + n2 + n3) / 3
print(f"El promedio entre los tres números es: ",prom)