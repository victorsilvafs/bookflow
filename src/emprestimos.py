from datetime import date
from database import conectar


def realizar_emprestimo():
    print("\n=== REALIZAR EMPRÉSTIMO ===")

    conexao = conectar()
    cursor = conexao.cursor()

    # ==========================================
    # LISTAR LEITORES
    # ==========================================

    cursor.execute("""
        SELECT id, nome, email
        FROM usuarios
        ORDER BY nome
    """)

    leitores = cursor.fetchall()

    if not leitores:
        print("\n❌ Não existem leitores cadastrados.")
        conexao.close()
        return

    print("\n=== LEITORES ===")

    for leitor in leitores:
        id_leitor, nome, email = leitor

        print(
            f"ID: {id_leitor} | "
            f"Nome: {nome} | "
            f"E-mail: {email}"
        )

    try:
        usuario_id = int(input("\nDigite o ID do leitor: "))
    except ValueError:
        print("❌ ID inválido.")
        conexao.close()
        return

    # Verificar se o leitor existe
    cursor.execute("""
        SELECT nome
        FROM usuarios
        WHERE id = ?
    """, (usuario_id,))

    usuario = cursor.fetchone()

    if not usuario:
        print("\n❌ Leitor não encontrado.")
        conexao.close()
        return

    # ==========================================
    # LISTAR LIVROS DISPONÍVEIS
    # ==========================================

    cursor.execute("""
        SELECT id, titulo, autor, quantidade
        FROM livros
        WHERE quantidade > 0
        ORDER BY titulo
    """)

    livros = cursor.fetchall()

    if not livros:
        print("\n❌ Não existem livros disponíveis.")
        conexao.close()
        return

    print("\n=== LIVROS DISPONÍVEIS ===")

    for livro in livros:
        id_livro, titulo, autor, quantidade = livro

        print(
            f"ID: {id_livro} | "
            f"Título: {titulo} | "
            f"Autor: {autor} | "
            f"Disponíveis: {quantidade}"
        )

    try:
        livro_id = int(input("\nDigite o ID do livro: "))
    except ValueError:
        print("❌ ID inválido.")
        conexao.close()
        return

    # ==========================================
    # VERIFICAR SE O LIVRO EXISTE
    # ==========================================

    cursor.execute("""
        SELECT titulo, quantidade
        FROM livros
        WHERE id = ?
    """, (livro_id,))

    livro = cursor.fetchone()

    if not livro:
        print("\n❌ Livro não encontrado.")
        conexao.close()
        return

    titulo, quantidade = livro

    # ==========================================
    # VERIFICAR ESTOQUE
    # ==========================================

    if quantidade <= 0:
        print("\n❌ Livro indisponível para empréstimo.")
        conexao.close()
        return

    # ==========================================
    # VERIFICAR EMPRÉSTIMO DUPLICADO
    # ==========================================

    cursor.execute("""
        SELECT id
        FROM emprestimos
        WHERE usuario_id = ?
        AND livro_id = ?
        AND data_devolucao IS NULL
    """, (usuario_id, livro_id))

    emprestimo_existente = cursor.fetchone()

    if emprestimo_existente:
        print("\n❌ Este leitor já possui este livro emprestado.")
        conexao.close()
        return

    # ==========================================
    # REALIZAR EMPRÉSTIMO
    # ==========================================

    data_emprestimo = date.today().isoformat()

    cursor.execute("""
        INSERT INTO emprestimos
        (
            usuario_id,
            livro_id,
            data_emprestimo
        )
        VALUES (?, ?, ?)
    """, (
        usuario_id,
        livro_id,
        data_emprestimo
    ))

    # Diminuir quantidade disponível
    cursor.execute("""
        UPDATE livros
        SET quantidade = quantidade - 1
        WHERE id = ?
    """, (livro_id,))

    conexao.commit()
    conexao.close()

    print("\n" + "=" * 40)
    print("✅ EMPRÉSTIMO REALIZADO COM SUCESSO!")
    print("=" * 40)
    print(f"👤 Leitor: {usuario[0]}")
    print(f"📚 Livro: {titulo}")
    print(f"📅 Data: {data_emprestimo}")
    print("=" * 40)


def devolver_livro():
    print("\n=== DEVOLVER LIVRO ===")

    conexao = conectar()
    cursor = conexao.cursor()

    # ==========================================
    # LISTAR EMPRÉSTIMOS ATIVOS
    # ==========================================

    cursor.execute("""
        SELECT
            emprestimos.id,
            usuarios.nome,
            livros.titulo,
            emprestimos.data_emprestimo
        FROM emprestimos

        INNER JOIN usuarios
            ON usuarios.id = emprestimos.usuario_id

        INNER JOIN livros
            ON livros.id = emprestimos.livro_id

        WHERE emprestimos.data_devolucao IS NULL

        ORDER BY emprestimos.id
    """)

    emprestimos = cursor.fetchall()

    if not emprestimos:
        print("\n❌ Não existem empréstimos ativos.")
        conexao.close()
        return

    print("\n=== EMPRÉSTIMOS ATIVOS ===")

    for emprestimo in emprestimos:
        (
            id_emprestimo,
            usuario,
            livro,
            data_emprestimo
        ) = emprestimo

        print(f"""
ID: {id_emprestimo}
👤 Leitor: {usuario}
📚 Livro: {livro}
📅 Data do empréstimo: {data_emprestimo}
------------------------------
""")

    # ==========================================
    # SELECIONAR EMPRÉSTIMO
    # ==========================================

    try:
        id_emprestimo = int(
            input(
                "Digite o ID do empréstimo que deseja devolver: "
            )
        )
    except ValueError:
        print("❌ ID inválido.")
        conexao.close()
        return

    # ==========================================
    # VERIFICAR EMPRÉSTIMO
    # ==========================================

    cursor.execute("""
        SELECT livro_id
        FROM emprestimos
        WHERE id = ?
        AND data_devolucao IS NULL
    """, (id_emprestimo,))

    emprestimo = cursor.fetchone()

    if not emprestimo:
        print(
            "\n❌ Empréstimo não encontrado "
            "ou já foi devolvido."
        )

        conexao.close()
        return

    livro_id = emprestimo[0]

    # ==========================================
    # REGISTRAR DEVOLUÇÃO
    # ==========================================

    data_devolucao = date.today().isoformat()

    cursor.execute("""
        UPDATE emprestimos
        SET data_devolucao = ?
        WHERE id = ?
    """, (
        data_devolucao,
        id_emprestimo
    ))

    # Aumentar estoque
    cursor.execute("""
        UPDATE livros
        SET quantidade = quantidade + 1
        WHERE id = ?
    """, (livro_id,))

    conexao.commit()
    conexao.close()

    print("\n" + "=" * 40)
    print("✅ LIVRO DEVOLVIDO COM SUCESSO!")
    print("=" * 40)
    print(f"📅 Data da devolução: {data_devolucao}")
    print("=" * 40)