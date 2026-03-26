import os
from rich.console import Console

restaurantes = [{'nome':'Japa Sushi','categoria':'Japonesa', 'ativo':True},
                {'nome':'Pizza Bar', 'categoria':'Pizza', 'ativo':False},
                {'nome': 'Fulanito', 'categoria':'Mediterrânea','ativo':True},
                
                ]

def exibir_nome_do_programa ():
    print("""
░██████╗░█████╗░██████╗░░█████╗░██████╗░  ███████╗██╗░░██╗██████╗░██████╗░███████╗░██████╗░██████╗
██╔════╝██╔══██╗██╔══██╗██╔══██╗██╔══██╗  ██╔════╝╚██╗██╔╝██╔══██╗██╔══██╗██╔════╝██╔════╝██╔════╝
╚█████╗░███████║██████╦╝██║░░██║██████╔╝  █████╗░░░╚███╔╝░██████╔╝██████╔╝█████╗░░╚█████╗░╚█████╗░
░╚═══██╗██╔══██║██╔══██╗██║░░██║██╔══██╗  ██╔══╝░░░██╔██╗░██╔═══╝░██╔══██╗██╔══╝░░░╚═══██╗░╚═══██╗
██████╔╝██║░░██║██████╦╝╚█████╔╝██║░░██║  ███████╗██╔╝╚██╗██║░░░░░██║░░██║███████╗██████╔╝██████╔╝
╚═════╝░╚═╝░░╚═╝╚═════╝░░╚════╝░╚═╝░░╚═╝  ╚══════╝╚═╝░░╚═╝╚═╝░░░░░╚═╝░░╚═╝╚══════╝╚═════╝░╚═════╝░  
""")

def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

def finalizar_app():
    exibir_subtitulo('Finalizar app')

def exibir_opcoes():
    print('1. Cadastrar restaurantes')
    print('2. Listar restaurantes')
    print('3. Alterar estado do restaurante')
    print('4. Sair\n')

def voltar_ao_menu_principal():
    input('Digite uma tecla para voltar ao menu principal: ')

def exibir_subtitulo(texto):
    limpar_tela()
    largura = (len(texto) + 4)
    print('*' * largura)
    print(f'* {texto} *')
    print('*' * largura)
    print()


def opcao_invalida():
    print('Opção inválida')
    voltar_ao_menu_principal()
    
  
def listar_restaurantes():
    exibir_subtitulo('Listando restaurantes ')

    print(f'{'*Nome do restaurante*':<22} {'*Categoria*':<22} {'*Status*'}')
    for restaurante in restaurantes:
        nome_restaurante = restaurante['nome']
        categoria = restaurante['categoria']
        ativo = 'ativado' if restaurante['ativo'] else 'desativado'
        print(f'-{nome_restaurante:<20} | {categoria:<20} | {ativo}\n')

    voltar_ao_menu_principal()
   

def cadastrar_novo_restaurante():
    '''Essa função é responsável por cadastrar um novo restaurante
    
    Inputs:
    - Nome do restaurante
    - Categoria do restaurante

    Outputs:
    - Adiciona um novo restaurante bem como sua categoria à lista de restaurantes
    '''
    exibir_subtitulo('--Cadastro de novos restaurantes--')
    nome = input('Digite o nome do restaurante que deseja cadastrar: ')
    categoria = input('Digite a categoria: ')
    restaurantes.append({'nome':nome, 'categoria':categoria, 'ativo':False})
    
    print(f'O restaurante {nome} foi cadastrado com sucesso.')
    voltar_ao_menu_principal()
    
def alterar_estado_restaurante():
    exibir_subtitulo('--Alteração de estado--')
    nome_restaurante = input('Digite o nome do restaurante que deseja alterar: ')
    #Variável criada para saber se esse restaurante já foi encontrado ou não. Ele é falso porque não foi encontrado ainda.
    restaurante_encontrado = False 
    for restaurante in restaurantes:
        if nome_restaurante == restaurante['nome']:
            restaurante_encontrado = True
            # O restaurante na chave 'ativo' vai ser igual a inversão do valor que ele tem.
            restaurante['ativo'] = not restaurante['ativo']
            mensagem = f'O restaurante {nome_restaurante} foi ativado com sucesso.' if restaurante ['ativo'] else f'O restaurante {nome_restaurante} foi desativado com sucesso.'
            print(mensagem)
    if not restaurante_encontrado:
        print('O restaurante não foi encontrado.')


    voltar_ao_menu_principal()

def escolher_opcao():
    try:
        opcao_escolhida = int(input('Escolha uma opção: '))
        if opcao_escolhida == 1:
            cadastrar_novo_restaurante()
            return True
        elif opcao_escolhida == 2:
            listar_restaurantes()
            return True
        elif opcao_escolhida == 3:
            alterar_estado_restaurante()
            return True
        elif opcao_escolhida == 4:
            finalizar_app()
            return False
        else:
            opcao_invalida()
            return True
    except Exception as e:
        print(f'Erro: {e}')    
        return True


def main():
    while True:
        os.system('cls')
        exibir_nome_do_programa()
        exibir_opcoes()

        continuar = escolher_opcao()

        if not continuar:
            break

if __name__ == '__main__':
    main()