# Calculadora en Python - TP2
# Versión 2.0 con menú interactivo
# Autor: Ranilla

def mostrar_menu():
    print("\n" + "="*35)
    print("     CALCULADORA v2.0")
    print("="*35)
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Salir")
    print("="*35)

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

def main():
    print("¡Bienvenido a la Calculadora!")
    
    while True:
        mostrar_menu()
        
        try:
            opcion = int(input("Seleccione una opción (1-5): "))
            
            if opcion == 5:
                print("¡Gracias por usar la calculadora!")
                break
            
            if opcion in [1, 2, 3, 4]:
                num1 = float(input("Ingrese el primer número: "))
                num2 = float(input("Ingrese el segundo número: "))
                
                if opcion == 1:
                    print(f"\n✅ Resultado: {num1} + {num2} = {sumar(num1, num2)}")
                elif opcion == 2:
                    print(f"\n✅ Resultado: {num1} - {num2} = {restar(num1, num2)}")
                elif opcion == 3:
                    print(f"\n✅ Resultado: {num1} × {num2} = {multiplicar(num1, num2)}")
                elif opcion == 4:
                    print(f"\n✅ Resultado: {num1} ÷ {num2} = {dividir(num1, num2)}")
            else:
                print("\n❌ Opción inválida")
                
        except ValueError:
            print("\n❌ Error: Ingrese un número válido")

if __name__ == "__main__":
    main()