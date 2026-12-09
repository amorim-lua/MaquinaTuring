# Luana Amorim - 552990
# Opcao 2 - Implementar uma máquina de Turing com instrução quádrupla

# infos: fita infinita de um dos lados, 
# qi (estado) sJ (simbolo sendo lido) L (left ou right) ql (prox estado)

# A máquina irá parar quando não houver o par “qi sj” no conjunto de instruções sendo
# considerada a saída o que estiver na fita.
# Implemente de forma a mostrar a execução passo a passo mostrando a instrução a
# ser executada, a posição do cabeçote e o estado da fita.

n = 100000 #tamanho da fita
input = "abc def"

class MaquinaTuring: 
    def __init__(self, input, n):
        self.state = '0'
        self.cabeca = 0
        self.instrucoes = {
            ('0','L') : ('0', '-', 'L', '0'), #fica na mesma posicao quando receber um branco e a instrução L
            ('0','-') : ('0', ' ', 'R', '1'), #le um branco, recebe a instrucao R e avanca
            ('0','*') : ('0','*','R','2'), #le qualquer simbolo e avanca
            ('1','*') : ('1','*','R','2'), # le qualquer simbolo e avanca
            ('1','-') : ('1','*','R','1'), #le branco e procura outro caractere
            # para aquando achar dois brancos seguidos
            ('2','-') : ('2', ' ', 'R', 'FIM'),
            ('2','*') : ('2','*','R','1'),
        }
            
        self.fita = ''.join(['-'] * n) #cria a fita, o simbilo - é um posicao vazia
        self.fita = self.fita[:self.cabeca] + input + self.fita[self.cabeca: + len(input):]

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

            self.fita = self.fita[:self.cabeca] + novo_simbolo + self.fita[self.cabeca + 1:]

            print(self.state, simbolo_atual, novo_simbolo, proximo_estado)

            if self.state == proximo_estado and movimento == 0:
                break
            self.state = proximo_estado
            self.cabeca += movimento

mt = MaquinaTuring(input, n)
mt.simular()

                

