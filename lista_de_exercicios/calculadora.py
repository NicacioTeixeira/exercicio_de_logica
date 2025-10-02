# Calculadora com Múltiplas Operações: Crie um programa que simule uma
# calculadora que realiza 3 operações. Use um laço for para ler dois números e a
# operação (+, -, *, /). Use match case para executar a operação. Se for uma divisão por
# zero, imprima uma mensagem de erro e peça para o usuário digitar os números e a
# operação novamente.

while True:
    n1 = int(input('Digite o n1: '))
    n2 = int(input('Digite o n2: '))

    print('Digite + para somar')
    print('Digite - para subtrair')
    print('Digite * para multiplicar')
    print('Digite / para dividir')

    op = input('Digite a operação: ')

    match op :
        case '+':
            print(n1+n2)
        case '-':
            print(n1 - n2)
        case '*':
            print(n1 * n2)
        case '/':
            print(n1 / n2)
        case _:
            print('erro')
