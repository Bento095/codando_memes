#imports
from collections import Counter
import time

def roteiro_motoca():
    casa = Casa()
    casa.adicionar()
    casa.listar()
    time.sleep(2)
    

#objeto motoca
class Casa: # nesta casa
    def __init__(self):
        #self.chines = Chineses()
        self.motoca = False
        self.temos = [] #temos
        self.requisitos_motoca = {'moto': 3, 'mulher': 2, 'colher': 2}
        self.requisitos_terceira = {'moto': 2, 'mulher': 2, 'arma': 2}

    def adicionar(self): #adiciona motos, mulheres e colheres
        print('essa casa parece tão vazia, que tal dar uma preencida nela:')
        while len(self.temos) < 10:
            try:
                escolha = int(input('adicionar ? \n1 - moto, 2 - mulher, 3 - colher, 8 - Chineses: '))
            except ValueError:
                print('Apenas numeros ate 3')
                continue
            match escolha :
                case 1:
                    print('Moto é bao, gostamos de moto, que tal mais uma?')
                    self.temos.append('moto')
                case 2:
                    print('Hmm, mulher é bom mas nao vamos deixar ela sozinha!')
                    self.temos.append('mulher')
                case 3:
                    print('Colher, quem diria que era isso que precisavamos.')
                    self.temos.append('colher')
                case 5:
                    print('chega')
                    break
                case 8:
                    print('Chineses, é, pq nao?')
                    self.temos.append('chineses')
                case 17:
                    print('Caralho, pra que armas?')
                    self.temos.append('arma')
                case 42:
                    print('É isso vai ser útil mesmo, uma toalha.')
                    self.temos.append('toalha')
                case 51:
                    print('sempre uma boa ideia!')
                    self.temos.append('pinga')
                case 69:
                    print('ate parece que alguem aqui faz isso.')
                    self.temos.append('remedio de broxa')
                case _:
                    print('Parece que não vamos colocar nada')
                    self.temos.append('cueca')
        



    def listar(self):  #checar se nao temos motos e se os chineses foram desrespeitados e define a rota

        if "moto" not in self.temos:
            print('parece que não temos motos')
            if 'chineses' in self.temos:
                chineses = Respeitaveis("os Chineses")
                chineses.respeitar()
                if chineses.respeito == False:
                    self.conhecer_motoca() #rota mulher motoca pronta!
        if self.checagem(self.requisitos_motoca):
            print(' Nessa casa temos motos, motos, mulheres e colheres e motos')
            continuar()
    

        
    def checagem(self, dicionario_requisitos): #agora faz a funçao genericamente a depender do dicionario recebido como argumento
        contar_temos = Counter(self.temos) #transforma a lista em um dicionario usando a frequencia de um item e um valor para sua chave
        for item, quantidade_minima in dicionario_requisitos.items(): #intera sobre os dicionarios verificando se os requisitos minimos sao suficientes
            if contar_temos[item] < quantidade_minima:
                #print(f"Comparando {item}: temos {contar_temos[item]}, precisamos de {quantidade_minima}") #debug
                #print('falha ao false') #debug
                print(contar_temos)
                continuar()

                return False
        #print('chegou ao true') #debug
        return True

    def conhecer_motoca(self): 
        print('Conhecestes a mulher motoca!')
        continuar()


class Respeitaveis:
    def __init__(self, nome):
        self.nome = nome
        self.respeito = True

    def respeitar(self):
        while True:
            try:
               #print('1 - Sim | 2 Não')
                resposta = int(input(f'Respeitar {self.nome} ? 1 - Sim | 2 Não'))

            except ValueError:
                print('\n[!] Digite apenas os números 1 ou 2.\n"')
                continue

            else:
                if resposta == 1:
                    self.respeito = True
                    print(f'Você respeitou {self.nome}!')
                    break # Sai do loop
                elif resposta == 2:
                    self.respeito = False
                    print(f'Você desrespeitou {self.nome}!')
                    break # Sai do loop
                else:
                    print("Opção inválida! Escolha 1 ou 2."
                    "ou voce respeita ou nao respeita")

def continuar():
    input('enter para continuar: ')

# adicionar a rota do meme VAI PEGAR FOGO NA MADEIRA caso vc conheça a mulher motoca e coloque fogo nas roupas do varal