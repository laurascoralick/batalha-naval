import random

class Tabuleiro:
  def __init__(self, numLinhas, numColunas, numNavios, numSubmarinos):
    self.numLinhas = numLinhas
    self.numColunas = numColunas
    # tabuleiro guardado como lista simples: 0 = vazio, 1 = tem barco
    self.tabuleiro = [0] * (self.numColunas * self.numLinhas)
    #
    self.numNavios = numNavios
    self.numSubmarinos = numSubmarinos
    #
    # nome do barco -> {(linha, coluna): 1 (inteiro) ou 0 (atingido)}
    self.posicaoEmbarcacoes = {}
    # (linha, coluna) -> nome do barco
    self.indiceReversoPosicoesBarcos = {}
    #
    # controles do jogo
    self.jogadasFeitas = set()   # posições já jogadas
    self.numJogadas = 0          # jogadas válidas (sem contar repetidas)
    self.naviosAfundados = 0
    self.submarinosAfundados = 0
    #
    self.posicionarBarcos()

  # ---------- criação do tabuleiro ----------
  def registrarBarco(self, nome, posicoes):
    self.posicaoEmbarcacoes[nome] = {}
    for (i, j) in posicoes:
      self.setPosicao(i, j, 1)
      self.posicaoEmbarcacoes[nome][(i, j)] = 1
      self.indiceReversoPosicoesBarcos[(i, j)] = nome

  def posicionarBarcos(self):
    # navios: 1 posição
    n = 0
    while n < self.numNavios:
      i = random.randrange(self.numLinhas)
      j = random.randrange(self.numColunas)
      if self.getPosicao(i, j) == 0:
        self.registrarBarco('b' + str(n), [(i, j)])
        n += 1

    # submarinos: 2 posições, na vertical ou na horizontal
    # (sorteia a orientação primeiro, assim nenhuma coluna/linha fica de fora)
    s = 0
    while s < self.numSubmarinos:
      if random.random() < 0.5:                      # vertical
        i = random.randrange(self.numLinhas - 1)
        j = random.randrange(self.numColunas)
        outra = (i + 1, j)
      else:                                          # horizontal
        i = random.randrange(self.numLinhas)
        j = random.randrange(self.numColunas - 1)
        outra = (i, j + 1)
      if self.getPosicao(i, j) == 0 and self.getPosicao(outra[0], outra[1]) == 0:
        self.registrarBarco('s' + str(s), [(i, j), outra])
        s += 1

  # ---------- acesso básico ----------
  def getDimensoes(self):
    return (self.numLinhas, self.numColunas)

  def getPosicao(self, i, j):
    return self.tabuleiro[i * self.numColunas + j]

  def setPosicao(self, i, j, valor):
    self.tabuleiro[i * self.numColunas + j] = valor

  # ---------- jogo ----------
  def foiJogada(self, i, j):
    return (i, j) in self.jogadasFeitas

  def barcoAfundado(self, nome):
    # afundou quando nenhuma posição do barco continua com valor 1
    return sum(self.posicaoEmbarcacoes[nome].values()) == 0

  def jogar(self, i, j):
    """Registra uma jogada válida e devolve o que aconteceu:
    'agua', 'atingiu', 'afundou_navio' ou 'afundou_submarino'."""
    self.jogadasFeitas.add((i, j))
    self.numJogadas += 1

    if (i, j) not in self.indiceReversoPosicoesBarcos:
      return 'agua'

    nome = self.indiceReversoPosicoesBarcos[(i, j)]
    self.posicaoEmbarcacoes[nome][(i, j)] = 0

    if not self.barcoAfundado(nome):
      return 'atingiu'

    if nome[0] == 'b':
      self.naviosAfundados += 1
      return 'afundou_navio'
    else:
      self.submarinosAfundados += 1
      return 'afundou_submarino'

  def ganhou(self):
    return (self.naviosAfundados == self.numNavios and
            self.submarinosAfundados == self.numSubmarinos)

  def getSimbolo(self, i, j):
    """Devolve qual caractere mostrar: █ não explorada, _ água,
    X afundado, ⌖ parcialmente atingido."""
    if not self.foiJogada(i, j):
      return '\u2588'
    if (i, j) not in self.indiceReversoPosicoesBarcos:
      return '_'
    nome = self.indiceReversoPosicoesBarcos[(i, j)]
    if self.barcoAfundado(nome):
      return 'X'
    return '\u2316'

def teste():
  linhas  = 6
  colunas = 6
  tabuleiro = Tabuleiro(linhas, colunas, 5, 3)
  sep = '  '
  for i in range(linhas):
    for j in range(colunas):
      print(str(tabuleiro.getPosicao(i, j)), end=sep)
    print()
