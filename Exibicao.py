#caracteres utilizados

def mostrarCaracteresUsados():
  print('O caractere _ é usado para água')
  print('O caractere X é usado para embarcação afundada')
  print('O caractere \u2316 é usado para embarcação parcialmente atingida')
  print('O caractere \u2588 é usado para denotar posição ainda não exploradas do tabuleiro')

def mostrarMenu():
  print()
  print('***** Batalha Naval *****')
  print()
  print()
  print('1 - Jogar')
  print('2 - Ver Melhores Pontuações')
  print('3 - Sair')

def mostrarTabuleiro(tab):
  numLinhas, numColunas = tab.getDimensoes()
  print()
  # cabeçalho com os números das colunas
  print('    ' + ' '.join(str(j + 1) for j in range(numColunas)))
  for i in range(numLinhas):
    letra = chr(ord('A') + i)
    linha = ' '.join(tab.getSimbolo(i, j) for j in range(numColunas))
    print(letra + ' | ' + linha)

def mostrarStatus(tab):
  print()
  print('Jogadas até agora: ', tab.numJogadas)
  print('Afundados até agora = Navios', tab.naviosAfundados, 'de', tab.numNavios,
        '| Submarinos', tab.submarinosAfundados, 'de', tab.numSubmarinos)

def mostrarMensagem(texto):
  print('==> ' + texto)

def mostrarVitoria():
  print()
  print('******* Você Ganhou!!!!!! *******')

def mostrarRanking(ranking):
  print()
  print('==== Melhores Pontuações ====')
  print('    Nome                # Jogadas')
  if len(ranking) == 0:
    print('  (ainda não há pontuações)')
  for posicao, (nome, jogadas) in enumerate(ranking, start=1):
    print('{:3d} {:<18}{:>8}'.format(posicao, nome, jogadas))
