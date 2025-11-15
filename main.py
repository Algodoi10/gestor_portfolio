tentativa = 0
tentativa_maxima = 3

while tentativa < tentativa_maxima:
    comando = input("Digite um comando (ABOUT, QUIT ou outro): ")

    # Ler a variável e tomar decisão usando if/elif/else
    if comando == "ABOUT":
        print("Bem vindo ao Gestor de portifólio do Alisson")
        break  # Para o loop

    elif comando == "QUIT":
        print("Saindo do gestor de portifólio do Alisson")
        print("Até logo!")
        break  # Para o loop

    else:
        tentativa += 1
        tentativa_restante = tentativa_maxima - tentativa

        if tentativa_restante > 0:
            print("ERRO: Comando desconhecido. Digite ABOUT ou QUIT para prosseguir")
            print(f"Você tem {tentativa_restante} tentativa(s) restante(s).")
            print()
        else:
            print("Você excedeu o número máximo de tentativas. Encerrando o programa.")
            print("Até logo!")