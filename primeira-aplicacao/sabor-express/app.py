import os


def exibir_nome_app():
    print(
        """
 █▀ ▄▀█ █▄▄ █▀█ █▀█   █▀▀ ▀▄▀ █▀█ █▀█ █▀▀ █▀ █▀
 ▄█ █▀█ █▄█ █▄█ █▀▄   ██▄ █░█ █▀▀ █▀▄ ██▄ ▄█ ▄█
 """
    )


def exibir_menu_opcoes():
    print("1. Cadastrar restaurante")
    print("2. Listar restaurante")
    print("3. Ativar restaurante")
    print("4. Sair")


def finalizar_app():
    os.system("cls")
    print("Finalizando o aplicativo...")


def escolher_opcao():
    opcao_escolhida = int(input("Escolha uma opção:"))
    print(f"Você escolheu a opção {opcao_escolhida}!")

    if opcao_escolhida == 1:
        print("Cadastrar restaurante")
    elif opcao_escolhida == 2:
        print("Listar restaurante")
    elif opcao_escolhida == 3:
        print("Ativar restaurante")
    else:
        finalizar_app()


def main():
    exibir_nome_app()
    exibir_menu_opcoes()
    escolher_opcao()


if __name__ == "__main__":
    main()
