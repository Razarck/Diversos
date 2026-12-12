import random


def conferir_chute(numeros_utilizados: list) -> int:
    while True:
        try:
            numeros = ""
            chute = int(input("Digite um número entre 1 e 100: "))
            if chute <= 0 or chute > 100:
                raise ValueError
            if chute in numeros_utilizados:
                print("Número repetido!", end=" (")
                print("Números já utilizados:", end=" ")
                for num in numeros_utilizados:
                    numeros += str(num) + ", "
                print(numeros[:-2] + ")")
                print("Por favor, tente novamente!")
                continue
            else:
                return chute
        except ValueError:
            print("Valor inválido! Por favor, tente novamente.")

def nivel_de_dificuldade() -> int:
    nivel = 0
    print("Qual o nível de dificuldade?")
    print("(1) Fácil (2) Médio (3) Difícil")
    while True:
        try:
            nivel = int(input("Defina o nível: "))
            if nivel not in {1, 2, 3}:
                raise ValueError
            if nivel == 1: return 20
            if nivel == 2: return 10
            if nivel ==3:  return 5
        except ValueError:
            print("Valor inválido. Por favor escolha entre as opções 1, 2 ou 3.")

def boas_vindas() -> None:
    print("*********************************")
    print("Bem vindo ao jogo de Adivinhação!")
    print("*********************************")

def main() -> None:
    boas_vindas()
    jogar_novamente = True
    numeros_utilizados = []

    while jogar_novamente:
        numero_secreto = random.randrange(1,101)
        total_de_tentativas = nivel_de_dificuldade()
        pontos = 100
        tentativa = 1
        numeros_utilizados.clear()
        while tentativa <= total_de_tentativas:
            print(f" Tentativa {tentativa} de {total_de_tentativas} ".ljust(29,"_").rjust(39,"_"))
            chute = conferir_chute(numeros_utilizados)
            print("Você digitou " , chute)
            numeros_utilizados.append(chute)
            tentativa += 1
            if chute == numero_secreto:
                print("Parabéns, você acertou!")
                break
            else:
                pontos -= 100/total_de_tentativas
                if chute > numero_secreto:
                    print("-> Você errou! O seu chute foi maior do que o número secreto.")
                else:
                    print("-> Você errou! O seu chute foi menor do que o número secreto.")
        if pontos == 100:
            print("Pontuação máxima! Você é sinistro!")
        elif pontos == 0:
            print("Você perdeu!\nMelhore!")
            print(f"O número era {numero_secreto}")
        else:
            print("Pontuação: ", pontos)
        continuar = input("Jogar novamente s/N?\n")
        if continuar.upper() != "S":
            print("Até a próxima ;)")
            jogar_novamente = False

main()