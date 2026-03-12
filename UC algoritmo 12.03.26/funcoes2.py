#sem função
print("Python é fácil")
print("Python é fácil")
print("Python é fácil")

#com função
def exibirMensagem():
    print("Olá, mundo!")

exibirMensagem()

#Função como parâmetro
def saudar(nome):
    print(f"Olá, {nome}!")

saudar("Woojin")
saudar("Louis")


def exibirMensagem(nome, mensagem):
    print(f"{mensagem}, {nome}")

exibirMensagem("Louis", "Bom dia")

#Parâmetros nomeados
exibirMensagem(nome = "Woojin", mensagem = "Boa noite")

#Função que retorna média
def calcularMedia(nota1, nota2):
    media = (nota1 + nota2) / 2
    return media

resultado = calcularMedia(8.0, 9.0)
print(f"Média: {resultado}")