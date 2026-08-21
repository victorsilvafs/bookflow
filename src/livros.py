from database import conectar


def cadastrar_livro():
    print("\n=== CADASTRAR LIVRO ===")

    titulo = input("Título: ").strip()
    autor = input("Autor: ").strip()

    if not titulo:
        print("\n O título não pode ficar vazio")
        return

    if not autor:
        print("\n O autor não pode ficar vazio.")
        return
    
    try:
        quantidade = int(input("Quantidade: "))

        if quantidade < 0:
            print("A quantidade não pode ser negativa")
            return

    except ValueError:
        print("Digite uma quantidade valida")
        return

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        INSERT INTO livros (titulo, autor, quantidade)
        VALUES (?, ?, ?)
    """, (titulo, autor, quantidade))

    conexao.commit()
    conexao.close()

    print("\n✅ Livro cadastrado com sucesso!")


def listar_livros():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        SELECT id, titulo, autor, quantidade
        FROM livros
        ORDER BY titulo
    """)

    livros = cursor.fetchall()

    conexao.close()

    print("\n=== LIVROS CADASTRADOS ===")

    if not livros:
        print("Nenhum livro cadastrado.")
        return

    for livro in livros:
        id_livro, titulo, autor, quantidade = livro

        print(f"""
ID: {id_livro}
Título: {titulo}
Autor: {autor}
Quantidade: {quantidade}
------------------------------
""")

def buscar_livro():
    termo = input("\nDigite o título do livro: ")

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        SELECT id, titulo, autor, quantidade
        FROM livros
        WHERE titulo LIKE ?
        ORDER BY titulo
    """, (f"%{termo}%",))

    livros = cursor.fetchall()

    conexao.close()

    print("\n=== RESULTADO DA BUSCA ===")

    if not livros:
        print("Nenhum livro encontrado.")
        return

    for livro in livros:
        id_livro, titulo, autor, quantidade = livro

        print(f"""
ID: {id_livro}
Título: {titulo}
Autor: {autor}
Quantidade: {quantidade}
------------------------------
""")

def editar_livro():
    listar_livros()

    try:
        id_livro = int(input("\nDigite o ID do livro que deseja editar: "))
    except ValueError:
        print("❌ ID inválido.")
        return

    novo_titulo = input("Novo título: ")
    novo_autor = input("Novo autor: ")

    try:
        nova_quantidade = int(input("Nova quantidade: "))
    except ValueError:
        print("❌ Quantidade inválida.")
        return

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        UPDATE livros
        SET titulo = ?, autor = ?, quantidade = ?
        WHERE id = ?
    """, (novo_titulo, novo_autor, nova_quantidade, id_livro))

    if cursor.rowcount == 0:
        print("\n❌ Livro não encontrado.")
    else:
        conexao.commit()
        print("\n✅ Livro atualizado com sucesso!")

    conexao.close()

def excluir_livro():
    listar_livros()

    try:
        id_livro = int(input("\nDigite o ID do livro que deseja excluir: "))
    except ValueError:
        print("❌ ID inválido.")
        return

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        SELECT titulo
        FROM livros
        WHERE id = ?
    """, (id_livro,))

    livro = cursor.fetchone()

    if not livro:
        print("\n❌ Livro não encontrado.")
        conexao.close()
        return

    confirmacao = input(
        f"Tem certeza que deseja excluir '{livro[0]}'? (s/n): "
    ).lower()

    if confirmacao == "s":
        cursor.execute("""
            DELETE FROM livros
            WHERE id = ?
        """, (id_livro,))

        conexao.commit()
        print("\n✅ Livro excluído com sucesso!")
    else:
        print("\nOperação cancelada.")

    conexao.close()