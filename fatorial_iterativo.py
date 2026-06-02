import os
import sys
from bem_vindo import mensagem, nova_mensagem

mensagem()

while True:

    while True:
        try:
            numero = int(input("Digite um número: "))
            if numero < 0:
                print("O número deve ser maior ou igual a 0.")
                continue
            break
        except ValueError:
            print("Digite apenas números inteiros.")
            continue

    numero_original = numero

    fatorial = 1

    while numero > 1:
        fatorial *= numero
        numero -= 1

    print(f"O fatorial de {numero_original} é {fatorial}.")

    while True:
        continuar = input("Deseja continuar calculando os fatoriais ? (s/n) ")
        if continuar == "s":
            os.system("cls")
            nova_mensagem()
            break
        elif continuar == "n":
            sys.exit()
        else:
            print("Comando inválido, digite apenas 's' ou 'n'.")
            continue
