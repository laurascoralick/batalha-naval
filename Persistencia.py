import os

# o arquivo fica na mesma pasta do programa, não importa de onde ele for rodado
ARQUIVO = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ranking.txt')
MAX_REGISTROS = 10

def carregarRanking():
  """Lê o arquivo e devolve lista de (nome, jogadas) ordenada, menos jogadas primeiro."""
  ranking = []
  if not os.path.exists(ARQUIVO):
    return ranking
  with open(ARQUIVO, 'r', encoding='utf-8') as f:
    for linha in f:
      linha = linha.strip()
      if ';' not in linha:
        continue
      nome, jogadas = linha.rsplit(';', 1)
      if jogadas.isdigit():
        ranking.append((nome, int(jogadas)))
  ranking.sort(key=lambda par: par[1])
  return ranking

def gravarPontuacao(nome, jogadas):
  """Acrescenta a pontuação, reordena, mantém as melhores e regrava o arquivo."""
  nome = nome.replace(';', ' ').strip()
  if nome == '':
    nome = 'Anônimo'
  ranking = carregarRanking()
  ranking.append((nome, jogadas))
  ranking.sort(key=lambda par: par[1])   # sort é estável: empate mantém quem chegou antes
  ranking = ranking[:MAX_REGISTROS]
  with open(ARQUIVO, 'w', encoding='utf-8') as f:
    for n, j in ranking:
      f.write(n + ';' + str(j) + '\n')
  return ranking
