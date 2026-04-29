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
        print('essa casa parece tão vazia, que tal dar uma preenchida nela:')
        time.sleep(2)
        while len(self.temos) < 10:
            try:
                escolha = int(input('adicionar ? \n1 - moto, 2 - mulher, 3 - colher, 8 - Chineses: '))
            except ValueError:
                print('Apenas numeros ate 3')
                continue
            match escolha :
                case 1:
                    print('Moto é bão, gostamos de moto, que tal mais uma?')
                    self.temos.append('moto')
                case 2:
                    print('Hmm, mulher é bom mas não vamos deixar ela sozinha!')
                    self.temos.append('mulher')
                case 3:
                    print('Colher, quem diria que era isso que precisavamos.')
                    self.temos.append('colher')
                case 5:
                    print('chega')
                    break
                case 8:
                    print('Chineses, é, pq não?')
                    self.temos.append('chineses')
                case 17:
                    print('Caramba, pra que armas?')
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
        

    def listar(self):  #checar se nao temos motos, se os chineses foram desrespeitados define a rota
#Rota 1
        if 'moto' not in self.temos and 'chineses' not in self.temos:
            print('final sem chineses.  Quem diria que sentiriamos falta de chineses e motos para um lar de verdade.')
#Rota 2
        elif "moto" not in self.temos: #caminho caso nao tenha 
        #if self.checagem(self.requisitos_motoca): #tirei um false daqui
            print('parece que não temos motos')
            if 'chineses' in self.temos: #checar se tem chineses
                chineses = Respeitaveis("os Chineses")
                chineses.respeitar()
                if chineses.respeito == False:
                    print('Vergonha para você, vergonha pra tua vaca!')
                    #if self.checagem(self.requisitos_motoca): #tirei um false daqui #{'moto': 3, 'mulher': 2, 'colher': 2}
                    self.conhecer_motoca() #rota mulher motoca pronta!
#rota 3
                else:
                    print('Não temos motos, mas pelo menos você respeitou os Chineses.') # final com Chineses mas sem motos
        
#Rota 4
        if self.checagem(self.requisitos_motoca):
            print('Nessa casa temos motos, motos, mulheres e colheres e motos')
            continuar()  
#Rota 5
        #else:
        if self.checagem(self.requisitos_terceira):
            print('Nessa casa temos motos, mulheres e armas' \
            '\nNão mexa na primeira!')
            motos = Respeitaveis('as motos')
            motos.respeitar()
            if motos.respeito == False:
                print('Melhor parar por ai')
            print('Respeite a segunda')
            mulheres = Respeitaveis('as mulheres')
            mulheres.respeitar()
            if mulheres.respeito == False and motos.respeito == False:
                print('Conheceu a terceira! BAng Bang !'
                '\nFinal da Arma')
#Rota 6
            elif mulheres.respeito == False or motos.respeito == False:
                print('Vaza!'
                '\nVocê foi impedido de entrar na casa.')
#Rota 7
            else:
                print('E não conheceras a terceira!')

        '''if self.checagem(self.requisitos_motoca):
            print('Nessa casa temos motos, motos, mulheres e colheres e motos')
            continuar()'''
        
    
    def checagem(self, dicionario_requisitos): #agora faz a funçao genericamente a depender do dicionario recebido como argumento
        contar_temos = Counter(self.temos) #transforma a lista em um dicionario usando a frequencia de um item e um valor para sua chave
        for item, quantidade_minima in dicionario_requisitos.items(): #intera sobre os dicionarios verificando se os requisitos minimos sao suficientes
            if contar_temos[item] < quantidade_minima:
                print(f"Parece que temos {contar_temos[item]} {item}, precisamos de {quantidade_minima}") #debug
                #print('falha ao false') #debug
                #print(contar_temos) #debug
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
                resposta = int(input(f'Respeitar {self.nome} ? 1 - Sim | 2 Não '))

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
                    "ou voce respeita ou não respeita")

def continuar():
    input('Enter para continuar: ')

# adicionar a rota do meme VAI PEGAR FOGO NA MADEIRA caso vc conheça a mulher motoca e coloque fogo nas roupas do varal, implementação a seguir

'''
rotas
1: 0 motos e 0 chineses
2: 0 motos, mais de 1 chineses, desrespeitar os chineses. MULHER MOTOCA
3: 0 motos, mais de 1 chineses, respeitar os chineses.
4: 3 motos, 2 mulher, 2 colher.
5: 2 motos, 2 mulher, 2 arma, desrespeitar motos e mulheres.
6: 2 motos, 2 mulher, 2 arma, desrespeitar motos ou mulheres
7: 2 motos, 2 mulher, 2 arma, respeitar motos e mulheres,
'''