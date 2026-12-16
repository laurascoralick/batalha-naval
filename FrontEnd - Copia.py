import Tabuleiro
import Exibicao
import Persistencia

LINHAS = 6
COLUNAS = 6
NAVIOS = 5
SUBMARINOS = 3

def lerJogada(tab):
  """Pede a jogada. Devolve:
     None          -> o jogador desistiu (-1)
     (linha, col)  -> jogada válida e inédita (índices a partir de 0)
  Repete a pergunta enquanto a entrada for inválida ou repetida."""
  while True:
    texto = input(' Se quiser desistir digite -1: ').strip()
    if texto == '-1':
      return None

    partes = texto.split()
    if len(partes) != 2:
      Exibicao.mostrarMensagem('Entrada Inválida 1 (use o formato: linha coluna, ex: C 6)')
      continue

    letra, numero = partes[0].upper(), partes[1]
    if len(letra) != 1 or not numero.isdigit():
      Exibicao.mostrarMensagem('Entrada Inválida 2 (use o formato: linha coluna, ex: C 6)')
      continue

    i = ord(letra) - ord('A')
    j = int(numero) - 1
    if i < 0 or i >= LINHAS or j < 0 or j >= COLUNAS:
      Exibicao.mostrarMensagem('Entrada Inválida 3 (fora do tabuleiro)')
      continue

    if tab.foiJogada(i, j):
      Exibicao.mostrarMensagem('Jogada repetida! Escolha outra posição.')
      continue

    return (i, j)

def jogar():
  tab = Tabuleiro.Tabuleiro(LINHAS, COLUNAS, NAVIOS, SUBMARINOS)
  mensagens = {
    'agua': 'Água!!!!',
    'atingiu': 'Você atingiu um submarino!',
    'afundou_navio': 'Você afundou um navio!',
    'afundou_submarino': 'Você afundou um submarino!',
  }

  while not tab.ganhou():
    Exibicao.mostrarTabuleiro(tab)
    Exibicao.mostrarStatus(tab)
    print('Digite a posição para tentar (formato linha coluna)')
    jogada = lerJogada(tab)

    if jogada is None:        # desistiu: volta ao menu principal
      return

    resultado = tab.jogar(jogada[0], jogada[1])
    Exibicao.mostrarMensagem(mensagens[resultado])

  # saiu do loop porque ganhou
  Exibicao.mostrarTabuleiro(tab)
  Exibicao.mostrarVitoria()
  print()
  print('Melhores pontuações')
  nome = input('Digite seu nome: ')
  ranking = Persistencia.gravarPontuacao(nome, tab.numJogadas)
  Exibicao.mostrarRanking(ranking)

def menuPrincipal():
  while True:
    Exibicao.mostrarMenu()
    opcao = input('Escolha uma opção:').strip()
    if opcao == '1':
      jogar()
    elif opcao == '2':
      Exibicao.mostrarRanking(Persistencia.carregarRanking())
    elif opcao == '3':
      print('Finalizando programa')
      return
    else:
      Exibicao.mostrarMensagem('Opção inválida')
