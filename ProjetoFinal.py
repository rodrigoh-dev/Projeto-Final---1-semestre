entradas = []
saidas = []

print('\n')
print('----------------------------')
print('-    FINANÇAS  PESSOAIS    -')
print('----------------------------')

loop1 = True
while loop1 == True:
    print('----------------------------')
    print('- Digite seus ganhos ')
    print('----------------------------')
    descricao = input(f' - Descrição da entrada : ')
    valor = float(input(' - Valor: R$ '))
    entradas.append((descricao, valor))
    print('----------------------------')
    print('1- Sim ')
    print('2- Não ')
    adicionarRenda = int(input(' - Tem mais alguma renda? '))
    if adicionarRenda == 2:
        loop1 = False

loop2 = True
while loop2 == True:
    print('----------------------------')
    print('- Digite seus gastos: ')
    print('----------------------------')
    categoria = input(f' - Categoria do gasto : ')
    valor = float(input(' - Valor gasto: R$ '))
    saidas.append((categoria, valor))
    print('----------------------------')
    print('1- Sim ')
    print('2- Não ')
    adicionarGasto = int(input(' - Tem mais algum gasto? '))
    if adicionarGasto == 2:
        loop2 = False

totalEntradas = 0
totalSaidas = 0

for _, entrada in entradas:
    totalEntradas += entrada

for _, saida in saidas:
    totalSaidas += saida
    
saldo = totalEntradas - totalSaidas

with open('Minhas_Financas.txt', 'w',) as arquivo:

    arquivo.write('===== CONTROLE FINANCEIRO MENSAL =====')
    arquivo.write('\n\n')
    arquivo.write('ENTRADAS')
    arquivo.write('\n')
    arquivo.write('----------------------------')
    arquivo.write('\n')
    for descricao, valor in entradas:
        arquivo.write(f'{descricao}: R$ {valor:.2f}')    
        arquivo.write('\n')
    arquivo.write(f'Total de Entradas: R$ {totalEntradas:.2f}')
    arquivo.write('\n\n')

    arquivo.write('SAÍDAS')
    arquivo.write('\n')
    arquivo.write('----------------------------')
    arquivo.write('\n')
    for categoria, valor in saidas:
        arquivo.write(f'{categoria}: R$ {valor:.2f}')
        arquivo.write('\n')
    arquivo.write(f'Total de Saídas: R$ {totalSaidas:.2f}')
    arquivo.write('\n\n')

    arquivo.write('RELATÓRIO DO MÊS')
    arquivo.write('\n')
    arquivo.write('----------------------------')
    arquivo.write('\n')
    arquivo.write(f'Saldo Final: R$ {saldo:.2f}')
    arquivo.write('\n\n')

print('\n')
print('Arquivo Minhas_Financas.txt criado com sucesso!')