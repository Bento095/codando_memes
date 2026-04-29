#imports
import os
import sys
import time
from cueca import roteiro_cueca
from motoca import roteiro_motoca,continuar


#bloco main
def main():
    menu()
    
#bloco do menu
def menu():
    os.system('cls' if os.name == 'nt' else 'clear')
    print('1 Cueca ' \
    '\n2 Motoca' \
    '\n3 Sair: ')
    try:
        selecao = int(input('Selecione o seu caminho: '))
    except ValueError:
                print('Apenas numeros ate 3')
                continuar()
                menu()

    match selecao:
        case 1:
            print('Opção Índio')
            roteiro_cueca()
            menu()
        case 2:
            print('Meme da motoca')
            roteiro_motoca()
            time.sleep(2)
            menu()
        case 3:
            print('saindo...')
            time.sleep(1)
            sys.exit()
        case _:
            menu()


#chamar o main
if __name__ == '__main__':
    main()


    #no futuro nao sera ecolhida a rota como menu
    