from arvore import DecisionTree
from fila import Queue

class sistema:
    def __init__(self):
        self.arvore = DecisionTree()
        self.arvore.montar_arvore()
        self.fila_amarelo = Queue()
        self.fila_verde = Queue()
        self.fila_vermelho = Queue()
        self.fila_azul = Queue()
        self.fila_laranja = Queue()

    def interface(self):
        resposta = None
        print('==== Sistema de Triagem Manchester =====')
        try:
            resposta = int(input(
        '''
        1 - Cadastrar Paciente
        2 - Chamar Paciente
        3 - Mostrar status das filas
        0 - Sair
        Escolha: '''))
        except ValueError:
            print(f"Digite um valor corretamente!")

        return resposta

    def filtro(self, gravidade, nome):
        if gravidade == 'Amarelo':
            self.fila_amarelo.enqueue(f'{gravidade}: {nome}')
        elif gravidade == 'Vermelho':
            self.fila_vermelho.enqueue(f'{gravidade}: {nome}')
        elif gravidade == 'Azul':
            self.fila_azul.enqueue(f'{gravidade}: {nome}')
        elif gravidade == 'Laranja':
            self.fila_laranja.enqueue(f'{gravidade}: {nome}')
        elif gravidade == 'Verde':
            self.fila_verde.enqueue(f'{gravidade}: {nome}')

    def chamar_paciente(self):
        if self.fila_vermelho.count > 0:
            print(f'Paciente - {self.fila_vermelho.show_first()}')
            self.fila_vermelho.dequeue()
        elif self.fila_laranja.count > 0:
            print(f'Paciente - {self.fila_laranja.show_first()}')
            self.fila_laranja.dequeue()
        elif self.fila_amarelo.count > 0:
            print(f'Paciente - {self.fila_amarelo.show_first()}')
            self.fila_amarelo.dequeue()
        elif self.fila_verde.count > 0:
            print(f'Paciente - {self.fila_verde.show_first()}')
            self.fila_verde.dequeue()
        elif self.fila_azul.count > 0:
            print(f'Paciente - {self.fila_azul.show_first()}')
            self.fila_azul.dequeue()

    def main(self):
        while True:
            resposta = self.interface()
            if resposta == 1:
                nome = str(input('Qual o nome do paciente?: ')).strip()
                gravidade = self.arvore.classificar()
                print(f'Cor atribuida: {gravidade}')
                self.filtro(gravidade, nome)
                print(f'Paciente {nome} adicionado a fila {gravidade}')

            elif resposta == 2:
                self.chamar_paciente()

            elif resposta == 3:
                print(f'Fila vermelha: {self.fila_vermelho.show_fila()}')
                print(f'Fila laranja: {self.fila_laranja.show_fila()}')
                print(f'Fila amarela: {self.fila_amarelo.show_fila()}')
                print(f'Fila verde: {self.fila_verde.show_fila()}')
                print(f'Fila azul: {self.fila_azul.show_fila()}')

            elif resposta == 0:
                break

if __name__ == '__main__':
    system = sistema()
    system.main()
