import os
import sys
from bem_vindo import mensagem, nova_mensagem

def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n-1)

mensagem()

while True:

    while True:
        numero = input("Digite um número: ")
        try:
            numero = int(numero)
            if numero < 0:
                print("O número deve ser maior ou igual a 0.")
                continue
            break
        except ValueError:
            print("Digite apenas números inteiros.")
            continue

    numero_fatorial = factorial(numero)

    print(f"O fatorial do {numero} é {numero_fatorial}")


    while True:
        continuar = input("Deseja continuar ? (s/n) ")
        if continuar == "s":
            os.system("cls")
            nova_mensagem()
            break
        if continuar == "n":
            sys.exit()
        else:
            print("Comando inválido, digite apenas 's' ou 'n'.")
            continue