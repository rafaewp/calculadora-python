# Calculadora com interface gráfica, feita com o tkinter (já vem junto com o Python!)
#
# A ideia é imitar uma calculadora de mesa:
#   1. a pessoa digita um número
#   2. escolhe a operação
#   3. digita outro número
#   4. aperta "=" e vê o resultado

import tkinter as tk

# ---------- CORES ----------
COR_FUNDO = '#1e1e2e'
COR_VISOR = '#181825'
COR_TEXTO = '#cdd6f4'
COR_NUMERO = '#313244'
COR_OPERACAO = '#fab387'
COR_IGUAL = '#a6e3a1'
COR_LIMPAR = '#f38ba8'

# Cada lista é uma linha de botões na tela
BOTOES = [
    ['C', '⌫', '%', '÷'],
    ['7', '8', '9', '×'],
    ['4', '5', '6', '-'],
    ['1', '2', '3', '+'],
    ['±', '0', '.', '='],
]


# ---------- MATEMÁTICA ----------
def calcular(a, operacao, b):
    """Recebe dois números e a operação, e devolve o resultado."""
    if operacao == '+':
        return a + b
    elif operacao == '-':
        return a - b
    elif operacao == '×':
        return a * b
    elif operacao == '÷':
        return a / b  # se b for 0, o Python avisa com um ZeroDivisionError


def formatar(numero):
    """Deixa o número bonito: 5.0 vira 5, e 0.1 + 0.2 vira 0.3."""
    return f'{numero + 0:.12g}'  # o + 0 evita aparecer um "-0"


# ---------- MEMÓRIA DA CALCULADORA ----------
class Calculadora:
    """Guarda o que está no visor e a conta que está pela metade."""

    def __init__(self):
        self.limpar()

    def limpar(self):
        self.visor = '0'
        self.primeiro_numero = None
        self.operacao = None
        self.comecar_novo_numero = True   # a próxima tecla começa um número do zero?
        self.falta_segundo_numero = False  # escolheu a operação, mas ainda não o 2º número?

    def apertar(self, botao):
        # Depois de um erro, qualquer botão começa tudo de novo
        if self.visor == 'Erro':
            self.limpar()

        if botao in '0123456789.':
            self.digitar(botao)
        elif botao in '+-×÷':
            self.escolher_operacao(botao)
        elif botao == '=':
            self.mostrar_resultado()
        elif botao == 'C':
            self.limpar()
        elif botao == '⌫':
            self.apagar()
        elif botao == '%':
            self.porcentagem()
        elif botao == '±':
            self.trocar_sinal()

    def digitar(self, tecla):
        self.falta_segundo_numero = False
        if self.comecar_novo_numero:
            self.visor = '0'
            self.comecar_novo_numero = False

        if tecla == '.':
            if '.' not in self.visor:  # um número só pode ter um ponto
                self.visor += '.'
        elif self.visor == '0':
            self.visor = tecla  # evita números como 007
        elif len(self.visor) < 12:
            self.visor += tecla

    def apagar(self):
        # Só apaga o que foi digitado, nunca um resultado pronto
        if self.comecar_novo_numero:
            return
        self.visor = self.visor[:-1]
        if self.visor in ['', '-', '-0']:
            self.visor = '0'

    def porcentagem(self):
        self.visor = formatar(float(self.visor) / 100)
        self.comecar_novo_numero = True
        self.falta_segundo_numero = False

    def trocar_sinal(self):
        if self.visor.startswith('-'):
            self.visor = self.visor[1:]
        elif self.visor != '0':
            self.visor = '-' + self.visor
        self.falta_segundo_numero = False

    def escolher_operacao(self, operacao):
        # Se já existe uma conta esperando, resolve ela antes (ex: 2 + 3 + ...)
        if self.operacao is not None and not self.falta_segundo_numero:
            self.mostrar_resultado()
            if self.visor == 'Erro':
                return

        self.primeiro_numero = float(self.visor)
        self.operacao = operacao
        self.comecar_novo_numero = True
        self.falta_segundo_numero = True

    def mostrar_resultado(self):
        if self.operacao is None:
            return

        try:
            resultado = calcular(self.primeiro_numero, self.operacao, float(self.visor))
            self.visor = formatar(resultado)
        except ZeroDivisionError:
            self.visor = 'Erro'  # não existe divisão por zero!

        self.primeiro_numero = None
        self.operacao = None
        self.comecar_novo_numero = True


# ---------- JANELA ----------
def cor_do_botao(botao):
    if botao == '=':
        return COR_IGUAL
    elif botao == 'C':
        return COR_LIMPAR
    elif botao in '+-×÷':
        return COR_OPERACAO
    else:
        return COR_NUMERO


def criar_janela():
    calculadora = Calculadora()

    janela = tk.Tk()
    janela.title('Calculadora')
    janela.configure(bg=COR_FUNDO, padx=12, pady=12)
    janela.resizable(False, False)

    texto_visor = tk.StringVar(value='0')
    visor = tk.Label(janela, textvariable=texto_visor, font=('Consolas', 28), anchor='e',
                     bg=COR_VISOR, fg=COR_TEXTO, width=14, padx=12, pady=16)
    visor.grid(row=0, column=0, columnspan=4, sticky='we', pady=(0, 10))

    def clicar(botao):
        calculadora.apertar(botao)
        texto_visor.set(calculadora.visor)

    # Dois "for": um anda pelas linhas e o outro pelas colunas
    for linha, lista in enumerate(BOTOES, start=1):
        for coluna, botao in enumerate(lista):
            cor = cor_do_botao(botao)
            cor_letra = COR_TEXTO if cor == COR_NUMERO else COR_FUNDO
            tk.Button(janela, text=botao, font=('Consolas', 18, 'bold'), width=4, height=1,
                      bg=cor, fg=cor_letra, relief='flat', takefocus=0,
                      command=lambda b=botao: clicar(b)
                      ).grid(row=linha, column=coluna, padx=4, pady=4, sticky='nsew')

    # Também dá para usar o teclado
    teclas = {'*': '×', '/': '÷', ',': '.', '\r': '=', '\x08': '⌫', '\x1b': 'C'}

    def teclar(evento):
        botao = teclas.get(evento.char, evento.char)
        if botao and botao in '0123456789.+-×÷=%⌫C':
            clicar(botao)

    janela.bind('<Key>', teclar)
    return janela


if __name__ == '__main__':
    criar_janela().mainloop()
