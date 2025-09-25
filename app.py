import os

# restaurantes = ['Pizzaria', 'Hamburgueria', 'Fast-Food']
restaurantes = [{'nome' : 'Pizzaria', 'categoria' : 'Italiana', 'ativo' : False},
                {'nome' : 'Hamburgueria', 'categoria' : 'Hamburguer', 'ativo' : True},
                {'nome' : 'McDonalds', 'categoria' : 'FastFood', 'ativo' : True}
                ]

def exibir_nome_programa():
    ''' função que exibi nome do programa'''
    print("""
    ╭━━━╮╱╱╭╮╱╱╱╱╱╱╱╭━━━╮
    ┃╭━╮┃╱╱┃┃╱╱╱╱╱╱╱┃╭━━╯
    ┃╰━━┳━━┫╰━┳━━┳━╮┃╰━━┳╮╭┳━━┳━┳━━┳━━┳━━╮
    ╰━━╮┃╭╮┃╭╮┃╭╮┃╭╯┃╭━━┻╋╋┫╭╮┃╭┫┃━┫━━┫━━┫
    ┃╰━╯┃╭╮┃╰╯┃╰╯┃┃╱┃╰━━┳╋╋┫╰╯┃┃┃┃━╋━━┣━━┃
    ╰━━━┻╯╰┻━━┻━━┻╯╱╰━━━┻╯╰┫╭━┻╯╰━━┻━━┻━━╯
    ╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱┃┃
    ╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╰╯
        """)

def exibir_opcaos():
    ''' Função responsavel por mostrar as opçoes disponiveis no teminal'''
    print('1. Cadastrar reustaurante ')
    print('2. Listar reustaurante ')
    print('3. Alterar estado reustaurante ')
    print('4. Sair\n')

def finalizar_app():
    ''' Função responsavel a finalizar/sair do app'''
    exibir_subtitulo('Finalizando App')

def voltar_menu_principal():
    ''' Função para a volta ao menu principal'''
    input('\n Digite uma tecla para voltar ao menu principal: ')
    main()

def escolha_invalida():
    ''' Função para quando uma opção invalida e escolhida'''
    print('Escolha invalida')
    voltar_menu_principal()

def exibir_subtitulo(text):
    ''' Função responsavel pelo subtitulo e sua decoração'''
    os.system('cls')
    linha = '*' * (len(text))
    print(linha)
    print(text)
    print(linha)

def cadastrar_novo_restaurante():
    ''' Função responsavel a cadastrar novo restaurante
    
    Inputs:
    - Nome do restaurante
    - Categoria

    Outputs:
    - Adiciona um novo restaurante a lista de restaurantes
    
    '''
    exibir_subtitulo('Cadastrado Restaurante')
    nome_restaurante = input('nome do restaurante a ser cadastrado: ')
    categoria = input(f'Digite a Categoria do restaurante {nome_restaurante}: ')
    dados_restaurante = {'nome':nome_restaurante,'categoria':categoria, 'ativo': False}
    restaurantes.append(dados_restaurante)
    print(f'O restaurante {nome_restaurante} foi cadastrado')
    voltar_menu_principal()

def listar_restaurantes():
    '''Função usada para listar os restaurantes'''
    exibir_subtitulo('Listando restaurantes')

    print(f'{'Nome Restaurante'.ljust(22)} | {'Categoria'.ljust(20)} | Status')
    for restaurante in restaurantes:
        nome_restaurante = restaurante['nome']
        categoria = restaurante['categoria']
        ativo = 'ativado'if restaurante['ativo'] else 'desativado'
        print(f'- {nome_restaurante.ljust(20)} | {categoria.ljust(20)} | {ativo}')

    voltar_menu_principal()

def alterar_estado_restaurante():
    '''Função que realiza a alteração de status do restaurante'''
    exibir_subtitulo('Alternando estado do restaurante')
    nome_restaurante = input('Digite o nome do restaurante a ser alterado o estado: ')
    restaurante_encontrado = False
    for restaurante in restaurantes:
        if nome_restaurante == restaurante['nome']:
            restaurante_encontrado = True
            restaurante['ativo'] = not restaurante['ativo']
            msg = f'O restaurante {nome_restaurante} foi ativado' if restaurante['ativo'] else f'O restaurante {nome_restaurante} foi desativado'
            print(msg)   
    if not restaurante_encontrado:
        print('o restaurante não foi encontrado')

    voltar_menu_principal()

def escolher_opcoes():
    '''Função responsavel pela escolha do usuario pelo terminal'''
    try:
        escolha = int(input('Escolha opção: '))
        print (f'opção escolhida: {escolha}')

        if escolha == 1:
            cadastrar_novo_restaurante()
        elif escolha == 2:
            listar_restaurantes()
        elif escolha == 3:
            alterar_estado_restaurante()
        elif escolha == 4:
            finalizar_app()
        else:
            escolha_invalida()
    except Exception as e:
        print(e)
        escolha_invalida()

def main():
    os.system('cls')
    exibir_nome_programa()
    exibir_opcaos()
    escolher_opcoes()


if __name__ == '__main__':
    main()
