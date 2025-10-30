class Node:
    def __init__(self, question=None, yes_branch=None, no_branch=None, answer=None):
        self.question = question
        self.yes_branch = yes_branch
        self.no_branch = no_branch
        self.answer = answer

    def is_leaf(self):
        return self.answer is not None


class DecisionTree:
    def __init__(self):
        self.root = None

    def montar_arvore(self):
        verde = Node(answer='Verde')
        amarelo = Node(answer='Amarelo')
        laranja = Node(answer='Laranja')
        vermelho = Node(answer='Vermelho')
        azul = Node(answer='Azul')

        incomodo = Node(question='Está com incomodo leve?',
                        yes_branch=verde,
                        no_branch=azul
        )

        dor_intensa = Node(question='Está com dor intensa?',
                            yes_branch=amarelo,
                            no_branch=incomodo
        )

        consciente = Node(question='Está consciente?',
                          yes_branch=dor_intensa,
                          no_branch=laranja
        )

        self.root = Node(
            question='O paciente está respirando?',
            yes_branch= consciente,
            no_branch=vermelho
        )

    def classificar(self):
        return self.percorrer(self.root)

    def percorrer(self, node):
        if node.is_leaf():
            return node.answer

        print(f'Pergunta: {node.question}')
        resposta_usuario = input('Digite a sua resposta [S/N]: ').strip().upper()
        while resposta_usuario not in ['S', 'N']:
            print('\nPor favor escolha S ou N!!!\n')
            print(f'Pergunta: {node.question}')
            resposta_usuario = input('Digite a sua resposta [S/N]: ').strip().upper()
            if resposta_usuario in ['S', 'N']:
                break

        if resposta_usuario == 'S':
            return self.percorrer(node.yes_branch)
        else:
            return self.percorrer(node.no_branch)



