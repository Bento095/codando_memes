#bloco dos imports
import os
import random
import time

def roteiro_cueca():
    print('Indigena se aproxima de um Homem Branco\n')
    time.sleep(2)
    indio = Indio('Olá',True)
    time.sleep(2)
    print(f'{indio.saudacao}\n Diz o Nativo\n O homem branco traz uma cueca.\n')     
    indio.receber_cueca()
    time.sleep(2)
    print('Homem branco diz: Feche os olhos e peide!')
    indio.peidar()
    time.sleep(2)
    indio.checar_estado_cu()

#bloco do objeto
class Indio:
    def __init__(self,saudacao,cu):
        self.saudacao = saudacao
        self.cu = cu

    def receber_cueca(self):
        self.cuecaforte = random.choice([True, False])
        if self.cuecaforte == True:
            print('Indigena recebeu cueca Forte! (tecnologia colonial)')
            self.cu = False
        else:
            print('Indigena recebeu cueca Fraca!')
            self.cu = True
        
    def peidar(self):
        print('O Nativo fecha os olhos e peida...')
        time.sleep(2)

    def checar_estado_cu(self):
        if self.cu == True:
            print('estado do cu: Intacto porem rasgado')
            print('A cueca fraca permitiu a vasão dos gases, o indio continua forte.')
        else:
            print('Estado do cu: detruido, nao sobrou nada!')
            print('Devido à retenção excessiva de pressão pela CUECA FORTE...\n Quando indio abre os olhos, cu explode!')
        input('enter para continuar: ')

#no futuro sera rota apartir da casa