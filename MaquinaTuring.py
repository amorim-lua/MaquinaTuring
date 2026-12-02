# Luana Amorim - 552990
# Opcao 2 - Implementar uma máquina de Turing com instrução quádrupla

# infos: fita infinita de um dos lados, 
# qi (estado) sJ (simbolo sendo lido) L (left ou right) ql (prox estado)

#Entrada: BabcBdef 

# A máquina irá parar quando não houver o par “qi sj” no conjunto de instruções sendo
# considerada a saída o que estiver na fita.
# Implemente de forma a mostrar a execução passo a passo mostrando a instrução a
# ser executada, a posição do cabeçote e o estado da fita.

n = 100000 #tamanho da fita
input = "BabcBdef"

class MaquinaTuring: 
    def __init__(self, input, n):
        self.state = '0'
        self.cabeca = 0
        self.instrucoes = {
            ('0','L') : ('0', 'L', 'S', '0'), #fica na mesma posicao
            ('0','B') : ('0', 'B', ' ', '1'), #le B e escreve branco
            ('1','a') : ('1', 'a', 'R', '2'), #le a e vai p direita
            ('2','b') : ('2', 'b', 'R', '3'), #le b e vai p direita
            ('3','a') : ('3', 'c', 'R', '4'), #le c e vai p direita
            ('4','B') : ('4', 'B', ' ', '5'), 
            ('5','d') : ('5', 'd', 'R', '6'), #le d e vai para a direita
            ('6','e') : ('6', 'e', 'R', '7'), #le e vai p direita
            ('7','f') : ('7', 'f', 'S', '7')
        }
            
        self.fita = ''.join(['-'] * n) #cria a fita, o simbilo - é um posicao vazia
        self.fita = self.fita[:self.cabeca] + input + self.fita[self.cabeca:]


