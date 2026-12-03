def exibir(lista: list) -> None:
    for item in lista:
        print(item)

controle = True
while controle:
    dados_para_ordenar = input("Insira o texto que será ordenado: ")
    dados_para_ordenar = dados_para_ordenar.split()
    tipo = "" 
    while tipo != "1" or tipo != "2":   
        tipo = input("Ordem crescente (1)\nOrdem decrescente (2)\n")
        if tipo == "1":
            print("Você selecionou o ordenamento em ordem crescente")
            exibir(sorted(dados_para_ordenar, key=str.lower))
        else:
            exibir(sorted(dados_para_ordenar, key=str.lower, reverse = True))
        continuar = input("Continuar S/n?\n")
        if continuar.upper() != "S":
            controle = False
        break
print("Finalizado com êxito")
