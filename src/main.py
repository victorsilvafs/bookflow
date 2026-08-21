from database import criar_tabelas
from livros import (
    cadastrar_livro,
    listar_livros,
    buscar_livro,
    editar_livro,
    excluir_livro
)
from leitores import (
    cadastrar_leitor,
    listar_leitores,
    buscar_leitor,
    editar_leitor,
    excluir_leitor
)
from emprestimos import (
    realizar_emprestimo,
    devolver_livro
)
from relatorios import (
    mostrar_resumo,
    livros_mais_emprestados
)

def menu_livros():
    while True:
        print("\n" + "=" * 40)
        print("              📚 LIVROS")
        print("=" * 40)
        print("1. Cadastrar livro")
        print("2. Listar livros")
        print("3. Buscar livro")
        print("4. Editar livro")
        print("5. Excluir livro")
        print("0. Voltar")
        print("=" * 40)

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_livro()

        elif opcao == "2":
            listar_livros()

        elif opcao == "3":
            buscar_livro()

        elif opcao == "4":
            editar_livro()

        elif opcao == "5":
            excluir_livro()

        elif opcao == "0":
            break

        else:
            print("\n❌ Opção inválida.")


def menu_leitores():
    while True:
        print("\n" + "=" * 40)
        print("             👤 LEITORES")
        print("=" * 40)
        print("1. Cadastrar leitor")
        print("2. Listar leitores")
        print("3. Buscar leitor")
        print("4. Editar leitor")
        print("5. Excluir leitor")
        print("0. Voltar")
        print("=" * 40)

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_leitor()

        elif opcao == "2":
            listar_leitores()

        elif opcao == "3":
            buscar_leitor()

        elif opcao == "4":
            editar_leitor()

        elif opcao == "5":
            excluir_leitor()

        elif opcao == "0":
            break

        else:
            print("\n❌ Opção inválida.")


def menu_emprestimos():
    while True:
        print("\n" + "=" * 40)
        print("           🔄 EMPRÉSTIMOS")
        print("=" * 40)
        print("1. Realizar empréstimo")
        print("2. Devolver livro")
        print("0. Voltar")
        print("=" * 40)

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            realizar_emprestimo()

        elif opcao == "2":
            devolver_livro()

        elif opcao == "0":
            break

        else:
            print("\n❌ Opção inválida.")

def menu_relatorios():
    while True:
        print("\n" + "=" * 40)
        print("            📊 RELATÓRIOS")
        print("=" * 40)
        print("1. Ver resumo")
        print("2. Livros mais emprestados")
        print("0. Voltar")
        print("=" * 40)

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            mostrar_resumo()

        elif opcao == "2":
            livros_mais_emprestados()

        elif opcao == "0":
            break

        else:
            print("\n❌ Opção inválida.")


def menu_principal():
    while True:
        print("\n" + "=" * 50)
        print("                📚 BOOKFLOW")
        print("         Sistema de Gerenciamento")
        print("=" * 50)
        print("1. 📚 Livros")
        print("2. 👤 Leitores")
        print("3. 🔄 Empréstimos")
        print("4. 🔄 Relatórios")
        print("0. 🚪 Sair")
        print("=" * 50)

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            menu_livros()

        elif opcao == "2":
            menu_leitores()

        elif opcao == "3":
            menu_emprestimos()

        elif opcao == "4":
            menu_relatorios()

        

        elif opcao == "0":
            print("\n👋 Obrigado por usar o BookFlow!")
            break

        else:
            print("\n❌ Opção inválida.")


def main():
    criar_tabelas()
    menu_principal()


if __name__ == "__main__":
    main()