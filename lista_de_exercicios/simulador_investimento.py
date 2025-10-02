# Simulador de Investimento Simples: Uma fintech quer criar um programa para
# simular o crescimento de um investimento por 3 anos. Use um laço for para calcular o
# valor do investimento a cada ano, aplicando um juro fixo de 5%. O programa deve
# imprimir o valor no início de cada ano.

investimento = 1000

for ano in range(10):
    print(f'Resultados do ano {ano + 1}')
    investimento = investimento * 1.05
    mensagem = f'R$ {investimento: .2f}\n'

    with open ('invest.txt' , 'a', encoding='utf8') as file:
        file.write(mensagem)
        print(mensagem)


