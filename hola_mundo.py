def saludar(nombre):
    print(f"Hola, {nombre}! Bienvenido a Python y GitHub.")

def sumar(a, b):
    return a + b

def main():
    saludar("Programador")
    resultado = sumar(5, 7)
    print("La suma de 5 + 7 es:", resultado)

if __name__ == "__main__":
    main()
