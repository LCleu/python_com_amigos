#Implementar operações básicas (+, -, *, /). Cada um pode fazer sua versão em Python ou C.
#Conceitos: variáveis, funções, if/else.

#Função Principal
def calculadora():
    print("Bem vindo a calculadora!")
    print("Escolha a operação que deseja realizar:")
    print("1 - Soma")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")
    print("5 - Exponenciação")
    print("6 - Raiz Quadrada")
    print("7 - Fatorial")
    operacao = int(input())

    if operacao == 1:
        print("Você escolheu a soma!")
        a = int(input("Digite o primeiro número: "))
        b = int(input("Digite o segundo número: "))
        print("O resultado da soma é: ", soma(a, b))
    
    return



#Soma
def soma(a, b):
    return a + b


#Subtração
def subtracao(a, b):
    return a - b
#Multiplicação
def multiplicacao(a, b):
    return
#Divisão
def divisao(dividendo, divisor):
    return dividendo / divisor 
#Exponenciação

def exponenciacao(base, expoente):
    return
#Raiz Quadrada  
def raizes(num, raiz):
    return
#Fatorial
def fatorial(num):
    return

def main():
    calculadora()

if __name__ == "__main__":
    main()