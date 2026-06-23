import os

entradas = []
saidas = []

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def carregar_dados():
    global entradas, saidas

    caminho_entradas = os.path.join(BASE_DIR, 'Entradas.csv')
    if os.path.exists(caminho_entradas):
        with open(caminho_entradas, 'r', encoding='utf-8') as f:
            linhas = f.readlines()[2:]  # pula título
            for linha in linhas:
                if "Total" in linha or linha.strip() == "":
                    continue
                try:
                    desc, valor = linha.split(': R$')
                    entradas.append((desc.strip(), float(valor)))
                except:
                    pass

    caminho_saidas = os.path.join(BASE_DIR, 'Saidas.csv')
    if os.path.exists(caminho_saidas):
        with open(caminho_saidas, 'r', encoding='utf-8') as f:
            linhas = f.readlines()[2:]
            for linha in linhas:
                if "Total" in linha or linha.strip() == "":
                    continue
                try:
                    cat, valor = linha.split(': R$')
                    saidas.append((cat.strip(), float(valor)))
                except:
                    pass

def atualizar_arquivos():
    totalEntradas = sum(valor for _, valor in entradas)
    totalSaidas = sum(valor for _, valor in saidas)
    saldo = totalEntradas - totalSaidas

    with open(os.path.join(BASE_DIR, 'Entradas.csv'), 'w', encoding='utf-8') as arquivo:
        arquivo.write('===== ENTRADAS =====\n\n')
        for descricao, valor in entradas:
            arquivo.write(f'{descricao}: R$ {valor:.2f}\n')
        arquivo.write(f'\nTotal de Entradas: R$ {totalEntradas:.2f}')

    with open(os.path.join(BASE_DIR, 'Saidas.csv'), 'w', encoding='utf-8') as arquivo:
        arquivo.write('===== SAÍDAS =====\n\n')
        for categoria, valor in saidas:
            arquivo.write(f'{categoria}: R$ {valor:.2f}\n')
        arquivo.write(f'\nTotal de Saídas: R$ {totalSaidas:.2f}')

    with open(os.path.join(BASE_DIR, 'Relatorio.csv'), 'w', encoding='utf-8') as arquivo:
        arquivo.write('===== RELATÓRIO DO MÊS =====\n\n')
        arquivo.write(f'Total de Entradas: R$ {totalEntradas:.2f}\n')
        arquivo.write(f'Total de Saídas: R$ {totalSaidas:.2f}\n')
        arquivo.write(f'Saldo Final: R$ {saldo:.2f}\n')

    return totalEntradas, totalSaidas, saldo

carregar_dados()
atualizar_arquivos()


while True:
    print('\n===== CONSULTAR ARQUIVOS =====')
    print('1 - Ver Entradas')
    print('2 - Ver Saídas')
    print('3 - Ver Relatório')
    print('4 - Adicionar Entradas')
    print('5 - Adicionar Saídas')
    print('6 - Remover Entradas')
    print('7 - Remover Saídas')
    print('8 - Sair')

    opcao = input('\nEscolha uma opção: ')

    if opcao == '1':
        with open(os.path.join(BASE_DIR, 'Entradas.csv'), 'r', encoding='utf-8') as arquivo:
            print('\n' + arquivo.read())

    elif opcao == '2':
        with open(os.path.join(BASE_DIR, 'Saidas.csv'), 'r', encoding='utf-8') as arquivo:
            print('\n' + arquivo.read())

    elif opcao == '3':
        with open(os.path.join(BASE_DIR, 'Relatorio.csv'), 'r', encoding='utf-8') as arquivo:
            print('\n' + arquivo.read())

    elif opcao == '4':
        while True:
            print('\n===== Adicionar Entrada =====')
            descricao = input('Descrição: ')
            valor = float(input('Valor: '))
            entradas.append((descricao, valor))
            if input('Mais renda? (1 sim / 2 não): ') == '2':
                break
        atualizar_arquivos()

    elif opcao == '5':
        while True:
            print('\n===== Adicionar Saída =====')
            categoria = input('Categoria: ')
            valor = float(input('Valor: '))
            saidas.append((categoria, valor))
            if input('Mais gasto? (1 sim / 2 não): ') == '2':
                break
        atualizar_arquivos()
        
    elif opcao == '6':
        print('\n===== ENTRADAS =====')
        for i, (descricao, valor) in enumerate(entradas, start=1):
            print(f'{i} - {descricao}: R$ {valor:.2f}')
        if entradas:
            remover = int(input('\nNúmero para remover: '))
            if 1 <= remover <= len(entradas):
                entradas.pop(remover - 1)
                print('Removida com sucesso!')
            else:
                print('Número inválido!')
        else:
            print('Não há entradas para remover.')
        atualizar_arquivos()

    elif opcao == '7':
        print('\n===== SAÍDAS =====')
        for i, (categoria, valor) in enumerate(saidas, start=1):
            print(f'{i} - {categoria}: R$ {valor:.2f}')

        if saidas:
            remover = int(input('\nNúmero para remover: '))
            if 1 <= remover <= len(saidas):
                saidas.pop(remover - 1)
                print('Removida com sucesso!')
            else:
                print('Número inválido!')
        else:
            print('Não há saídas para remover.')
        atualizar_arquivos()

    elif opcao == '8':
        print('Encerrando...')
        break