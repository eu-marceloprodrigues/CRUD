from conexao_banco import criar_senha, ler_dados, alterar_dados, deletar_dados

def menu():
    return input(
        "\n===== MENU CRUD ====="
        "\n1 - Cadastrar usuário"
        "\n2 - Ler dados"
        "\n3 - Alterar senha"
        "\n4 - Deletar usuário"
        "\n0 - Sair"
        "\nEscolha uma opção: "
    )

while True:
    opcao = menu()

    if opcao == '1':
        idlog = input("Insira o id do usuário: ")
        senha = input("Insira a senha do usuário: ")
        criar_senha(idlog, senha)

    elif opcao == '2':
        ler_dados()

    elif opcao == '3':
        idlog = input("Insira o id do usuário: ")
        senha = input("Insira a nova senha: ")
        alterar_dados(idlog, senha)

    elif opcao == '4':
        idlog = input("Insira o id do usuário a ser deletado: ")
        deletar_dados(idlog)

    elif opcao == '0':
        print("👋 Saindo do sistema...")
        break

    else:
        print("❌ Opção inválida! Tente novamente.")
