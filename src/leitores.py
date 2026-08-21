from database import conectar


def cadastrar_leitor():
    print("\n=== CADASTRAR LEITOR ===")

    nome = input("Nome: ").strip()
    email = input("E-mail: ").strip()

    if not nome:
        print("\n O nome não pode ficar vazio.")
        return

    if not email:
        print("\n O e-mail não pode ficar vazio")
        return
    

    conexao = conectar()
    cursor = conexao.cursor()

    try:
        cursor.execute("""
            INSERT INTO usuarios (nome, email)
            VALUES (?, ?)
        """, (nome, email))

        conexao.commit()
        print("\n✅ Leitor cadastrado com sucesso!")

    except Exception:
        print("\n❌ E-mail já cadastrado.")

    conexao.close()


def listar_leitores():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        SELECT id, nome, email
        FROM usuarios
        ORDER BY nome
    """)

    leitores = cursor.fetchall()

    conexao.close()

    print("\n=== LEITORES CADASTRADOS ===")

    if not leitores:
        print("Nenhum leitor cadastrado.")
        return

    for leitor in leitores:
        id_leitor, nome, email = leitor

        print(f"""
ID: {id_leitor}
Nome: {nome}
E-mail: {email}
------------------------------
""")


def buscar_leitor():
    termo = input("\nDigite o nome do leitor: ")

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        SELECT id, nome, email
        FROM usuarios
        WHERE nome LIKE ?
        ORDER BY nome
    """, (f"%{termo}%",))

    leitores = cursor.fetchall()

    conexao.close()

    print("\n=== RESULTADO DA BUSCA ===")

    if not leitores:
        print("Nenhum leitor encontrado.")
        return

    for leitor in leitores:
        id_leitor, nome, email = leitor

        print(f"""
ID: {id_leitor}
Nome: {nome}
E-mail: {email}
------------------------------
""")


def editar_leitor():
    listar_leitores()

    try:
        id_leitor = int(input("\nDigite o ID do leitor: "))
    except ValueError:
        print("❌ ID inválido.")
        return

    novo_nome = input("Novo nome: ")
    novo_email = input("Novo e-mail: ")

    conexao = conectar()
    cursor = conexao.cursor()

    try:
        cursor.execute("""
            UPDATE usuarios
            SET nome = ?, email = ?
            WHERE id = ?
        """, (novo_nome, novo_email, id_leitor))

        if cursor.rowcount == 0:
            print("\n❌ Leitor não encontrado.")
        else:
            conexao.commit()
            print("\n✅ Leitor atualizado com sucesso!")

    except Exception:
        print("\n❌ Esse e-mail já está sendo utilizado.")

    conexao.close()


def excluir_leitor():
    listar_leitores()

    try:
        id_leitor = int(input("\nDigite o ID do leitor: "))
    except ValueError:
        print("❌ ID inválido.")
        return

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        SELECT nome
        FROM usuarios
        WHERE id = ?
    """, (id_leitor,))

    leitor = cursor.fetchone()

    if not leitor:
        print("\n❌ Leitor não encontrado.")
        conexao.close()
        return

    confirmacao = input(
        f"Tem certeza que deseja excluir '{leitor[0]}'? (s/n): "
    ).lower()

    if confirmacao == "s":
        cursor.execute("""
            DELETE FROM usuarios
            WHERE id = ?
        """, (id_leitor,))

        conexao.commit()
        print("\n✅ Leitor excluído com sucesso!")
    else:
        print("\nOperação cancelada.")

    conexao.close()