# Luana Amorim - 552990
# Opcao 2 - Implementar uma máquina de Turing com instrução quádrupla

# infos: fita infinita de um dos lados, 
# qi (estado) sJ (simbolo sendo lido) L (left ou right) ql (prox estado)

# A máquina irá parar quando não houver o par “qi sj” no conjunto de instruções sendo
# considerada a saída o que estiver na fita.
# Implemente de forma a mostrar a execução passo a passo mostrando a instrução a
# ser executada, a posição do cabeçote e o estado da fita.

n = 100000 #tamanho da fita
# input = "BabcBdef"

class MaquinaTuring: 
    def __init__(self, input, n):
        self.state = '0'
        self.cabeca = 0
        self.instrucoes = {
            ('0','L') : ('0', '-', 'L', '0'), #fica na mesma posicao quando receber um branco e a instrução L
            ('0','B') : ('0', '-', 'R', '1'), #le um branco, recebe a instrucao R e avanca
            # aceitar qualquer caractere até achar um branco 
            ('0','*') : ('0','*','R','2'),
            ('1','-') : ('1','*','R','1'),
            # para aquando achar dois brancos seguidos
            ('2','-') : ('2', '-', 'R', 'HALT'),
            ('2','*') : ('2','*','R','1'),
        }
            
        self.fita = ''.join(['-'] * n) #cria a fita, o simbilo - é um posicao vazia
        self.fita = self.fita[:self.cabeca] + input + self.fita[self.cabeca:]

    def simular(self):
        while(self.state, self.fita[self.cabeca]) in self.instrucoes or (self.state, '*') in self.instrucoes:
            simbolo_atual = self.fita[self.cabeca]

            if(self.state, simbolo_atual) in self.instrucoes:
                chave = (self.state,simbolo_atual)
            else:
                chave = (self.state, '*')

            est_origem, simb_orig, acao, proximo_estado = self.instrucoes[chave]
            novo_simbolo = simbolo_atual if simb_orig == '*' else simb_orig

            if acao == 'R':
                movimento = 1
            elif acao == 'L' and self.cabeca == 0:
                movimento = 0
            elif acao == 'L':
                movimento = -1

                

