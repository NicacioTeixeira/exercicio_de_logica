# Sistema de Pesquisa de Satisfação: Uma empresa de serviços precisa de um
# programa para coletar o nível de satisfação de 5 clientes. Use um laço for para pedir a
# nota (de 1 a 10) de cada cliente e, ao final, calcule e imprima a soma total das notas.

contador = 1
nota = 0

for nota in range(5):

    while contador < 6:

        nota_digitada = int(input(print(f'## (de 1 a 10), digite a {contador}ª nota do meu atendimento:')))
        nota += nota_digitada
        contador += 1

        print(f"soma das nota {nota}")


