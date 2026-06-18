# Calculadora en Python - TP2
# Autor: Ranilla

def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        return "Error: No se puede dividir entre cero"
    return a / b

print("=== CALCULADORA v1.0 ===")
print(f"Suma: 5 + 3 = {sumar(5, 3)}")
print(f"Resta: 5 - 3 = {restar(5, 3)}")
print(f"Multiplicación: 5 * 3 = {multiplicar(5, 3)}")
print(f"División: 5 / 3 = {dividir(5, 3)}")