# Criar categorias de palavras (filmes, lugares, biologia, objetos, aleatório)
# Implementar uma forma de lidar com palavras acentuadas
# Mudar a imagem de exibição para a derrota
# Remover das sugestões as palavras já utilizadas
# Modo dicionário: Palavras super difíceis com dicas
# Conferir biblioteca "Rich" para ver se tem como deixar mais bonito
# Colocar uma função para limpar a tela a cada rodada:
# import os
# def limpar_tela():
#   os.system("cls")

import random
import unicodedata

def exibir(A, B, C, D, E, F, G, placar, vidas, letras_utilizadas,extras):
    espaçador()
    print(A)
    print(B)
    print(C)
    print(D, "    ", "".join(placar))
    print(E)
    print(F)
    print(G,"Vidas = ", vidas)
    #print(extras)
    print("Caracteres utilizados:", " - ".join(letras_utilizadas), "\n")
    espaçador()
    return None

def somente_letra(palavra_secreta, letras_utilizadas) -> str:
    while True:
        palpite = input("Dê o seu palpite: ").upper()
        if len(palpite) == len(palavra_secreta):
            confirmar = input("Confirmar tentativa de adivinhar a palavra secreta? [s/N]").upper()
            if confirmar == "S":
                return palpite
            else:
                continue                        
        if palpite.isalnum() and (len(palpite) == 1):   
            if palpite in letras_utilizadas:
                print("Essa letra já foi utilizada. Escolha outra.")
                continue
            return palpite        
        else:
            print("Valor inválido. Tente novamente.")

def remover_acentos(texto):
    texto_nfd = unicodedata.normalize('NFD', texto)
    return "".join(c for c in texto_nfd if unicodedata.category(c) != 'Mn')

def mensagem_vitoria(palavra_secreta, vidas):
    espaçador()
    espaçador()
    mensagens_vitoria = ["Que pessoa extraordinária!", "Existe alguma coisa que você não saiba?","Sua família deve estar orgulhosa!", "Você é incrível!", "Virei seu fã!"]
    print("\n\n")
    print(random.choice(mensagens_vitoria))
    print("Você descobriu a palavra secreta: ", palavra_secreta)
    print("Restaram ", vidas," vidas\n\n")

def mensagem_derrota(palavra_secreta, vidas):
    espaçador()
    espaçador()
    mensagens_derrota = ["Você é um desperdício de oxigênio...", "Deixe algum ser vivo mais inteligente tentar!","Será que sua mãe te ama?", "Inacreditável, para você nenhum erro é impossível", "Não consigo nem te zoar, só consigo sentir pena"]
    print("\n\n\n")
    print(random.choice(mensagens_derrota))
    print("Você não descobriu a palavra secreta: ", palavra_secreta)
    print("Restaram ", vidas," vidas\n\n\n")


def buscar_palavras() -> list:
    palavras = list()
    escolha = input("Escolha a categoria.\n1- Filmes\n-> ")#\n2- Lugares\n3- Biologia\n4- Objeto")
    extras = list()
    while escolha not in ("1"): #,"2","3","4","5","6"):
        escolha = input("Valor inválido! Tente novamente.\n-> ")
    if escolha == "1":
        mensagem = "Você consegue descobrir o nome do filme em menos de 7 tentativas?"
        fhand = open("filmes.txt")
        for item in fhand:
            item =  item.rstrip()
            palavras.append(item.upper())
    if escolha == "6":
        frase = list()
        fhand = open("dicio.txt")
        for item in fhand:
            item =  item.rstrip()
            frase.append(item.upper())
        print("DEBUG: ", frase)
        palavras.append(frase[0][:frase[0].find("!")])
        extras =  "DICA: " + frase[0][frase[0].find("!")+1:].lower()
        print("DEBUG: ", "palavras: ",palavras, "extras: ",extras)
    return palavras, mensagem, extras

def espaçador() -> None:
    for i in range(8):
        print("")

def main() -> None:
    continuar_jogo = True
    palavras_utilizadas = list()
    print(''.center(47, "#")) 
    print('  Jogo da Forca  '.center(47, "#"))
    print(''.center(47, "#"),"\n")

    while continuar_jogo:
        A = "+------+"
        B = "|         "
        C = "|         "
        D = "|         "
        E = "|         "
        F = "|         "
        G = "-\-\-\-\-\-\-\-\ "      
        
        palavras, mensagem, extras = buscar_palavras()
        for item in palavras_utilizadas:
                palavras.remove(item)
        if len(palavras) == 0:
            print("Você esgotou as palavras do jogo :(")
            continuar_jogo = False
            break
            
        palavra_secreta = random.choice(palavras)
        print("DEBUG: ", palavra_secreta)
        
        placar = list()
        for letra in palavra_secreta:
            if letra == " ":
                placar.append(" ")
            elif letra == "-":
                placar.append("-")
            elif letra == ".":
                placar.append(".")
            elif letra == ":":
                placar.append(":")
            else:
                placar.append("-")
        
        letras_utilizadas = []
        vidas = 7  
        print(mensagem)
        
        while True:
            exibir(A, B, C, D, E, F, G, placar, vidas, letras_utilizadas, extras)
            palpite = somente_letra(palavra_secreta, letras_utilizadas)
            if len(palpite) == len(palavra_secreta):
                if palpite == palavra_secreta:
                    mensagem_vitoria(palavra_secreta, vidas)
                    palavras_utilizadas.append(palavra_secreta)
                    break
                    
                else: 
                    mensagem_derrota(palavra_secreta, vidas)
                    espaçador()
                    break
            else:
                letras_utilizadas.append(palpite)
                acertos = 0
                for i in range(len(palavra_secreta)):
                    if remover_acentos(palavra_secreta[i]) == palpite:
                        acertos += 1
                        placar[i] = palavra_secreta[i]
                if acertos == 0:
                    vidas -= 1
                    if vidas == 6:
                        B ="|    ( )    "
                    elif vidas == 5:
                        C = "|     |   "
                    elif vidas == 4:
                        C = "|    /|    "
                    elif vidas == 3:
                        C = "|    /|\  "
                    elif vidas == 2:
                        D = "|    /    "
                    elif vidas == 1:
                        D = "|    / \  "
                if placar == list(palavra_secreta):
                    mensagem_vitoria(palavra_secreta, vidas)
                    palavras_utilizadas.append(palavra_secreta)
                    break
                if vidas == 0:
                    mensagem_derrota(palavra_secreta, vidas)
                    espaçador()
                    break
           
        if input("Continuar? [s/N]    ").upper() != "S":
            continuar_jogo = False
        espaçador()
        espaçador()
        espaçador()
    print("Fim de jogo.\nAté a próxima!")

main()
