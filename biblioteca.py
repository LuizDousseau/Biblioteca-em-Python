print("Bem vindo a biblioteca")


livros = []
autores = []

# funcoes
def cadastrar():
 livro = input("Digite o nome do livro: ")
 livros.append(livro)
 autor = input("Digite o nome do autor do livro: ")
 autores.append(autor)

def listar():
 
 for livro, autor in zip(livros, autores):
    print(f"livro: {livro}")
    print(f"autor: {autor}")
 input("\nAperte enter para sair dessa tela.")

def pesquisa():
 item = input("\nEscreva o nome do livro: ")
 if item in livros:
  print("Encontrado!")
 else:
  print("Não Encontrado!")
 input("\nAperte enter para sair dessa tela.")
 
while True:
 escolha = input("\nOque deseja fazer?\n1 - Cadastrar livro\n2 - Listar livros\n3 - Pesquisar livro\n4 - Emprestar livro\n5 - Devolver livro\n6 - Remover livro\n0 - Sair\n\nDigite o numero da opção desejada:  ").strip()
 
 match escolha:
  case "0":
   print("Ate mais!")
   break
  case "1":
   cadastrar()
  case "2":
   listar()
  case "3":
   pesquisa()
  case _:
   print("Opção inválida!")


 
